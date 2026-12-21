"""Foydalanuvchi Mini App uchun REST API."""
from __future__ import annotations

import asyncio
import hashlib
import uuid
from datetime import date
from io import BytesIO
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from PIL import Image
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from . import rash
from .certificate import render_certificate
from .config import BOT_USERNAME, UPLOAD_DIR
from .db import Attempt, News, Test, User, get_setting, iso, utcnow
from .deps import current_user, get_session, test_dict, time_left, user_dict
from .loader import bot
from .services import full_name, media_url

# from aiogram.types import FSInputFile

router = APIRouter(prefix="/api")


# ------------------------------------------------------------------ yordamchilar
def attempt_item(a: Attempt, t: Test) -> dict:
    graded = a.status == "graded"
    sec = int(((a.submitted_at or a.started_at) - a.started_at).total_seconds()) if a.submitted_at else None
    return {"id": a.id, "code": t.code, "title": t.title, "status": a.status, "test_status": t.status,
            "started_at": iso(a.started_at), "submitted_at": iso(a.submitted_at),
            "percent": a.percent if graded else None, "level": (a.level or "") if graded else None,
            "rank": a.rank if graded else None, "participants": (t.stats or {}).get("participants"),
            "correct": a.correct if graded else None, "time_sec": sec, "finished_at": iso(t.finished_at),
            "has_cert": bool(graded and a.level)}


async def my_attempt(s: AsyncSession, user: User, attempt_id: int) -> tuple[Attempt, Test]:
    a = await s.get(Attempt, attempt_id)
    if not a or (a.user_id != user.id and not user.is_admin):
        raise HTTPException(404, "not_found")
    return a, await s.get(Test, a.test_id)


def template_file(version_path: Optional[str]) -> Optional[Path]:
    return (UPLOAD_DIR / version_path) if version_path else None

#
# def cert_data(owner: User, t: Test, a: Attempt) -> dict:
#     d0 = (t.finished_at or a.submitted_at or utcnow()).date()
#     return {"name": full_name(owner).upper(), "level": a.level, "percent": f"{a.percent:.1f}%", "code": t.code,
#             "number": f"BRM-{t.code}-{a.id:05d}", "issued": d0.strftime("%d.%m.%Y"),
#             "expires": rash.add_years(d0, 3).strftime("%d.%m.%Y"), "qr_url": f"https://t.me/{BOT_USERNAME}"}


def cert_data(owner: User, t: Test, a: Attempt) -> dict:
    d0 = (t.finished_at or a.submitted_at or utcnow()).date()
    sections = []
    for item in (a.details or []):
        if isinstance(item, dict) and item.get("section") and item.get("percent") is not None:
            sections.append((item["section"], item["percent"]))
    return {
        "name": full_name(owner).upper(),
        "familiya": (owner.last_name or "").upper(),
        "ism": (owner.first_name or "").upper(),
        "subject": t.title or "Tarix",
        "score": f"{a.score:g}" if a.score is not None else "—",
        "level": a.level,
        "percent": f"{a.percent:.1f}%",
        "code": t.code,
        "number": f"BRM-{t.code}-{a.id:05d}",
        "issued": d0.strftime("%d.%m.%Y"),
        "expires": rash.add_years(d0, 3).strftime("%d.%m.%Y"),
        "bolimlar": sections,
        "qr_url": f"https://t.me/{BOT_USERNAME}?start=cert_{a.id}" if BOT_USERNAME else None,
    }


async def make_cert(s: AsyncSession, a: Attempt, t: Test, owner: User) -> Path:
    tpl = await get_setting(s, "cert_template", "")
    ver = await get_setting(s, "cert_version", "0")
    data = cert_data(owner, t, a)
    key = hashlib.md5(f"{ver}|{tpl}|{data}|{owner.selfie}".encode()).hexdigest()[:12]
    out = UPLOAD_DIR / "certs" / f"{a.id}_{key}.png"
    if not out.exists():
        png = await asyncio.to_thread(render_certificate, template_file(tpl), data,
                                      (UPLOAD_DIR / owner.selfie) if owner.selfie else None)
        out.write_bytes(png)
    return out


# ------------------------------------------------------------------ profil
@router.get("/me")
async def me(user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    # Telegramdagi username o'zgargan bo'lsa chat_id orqali yangilab olinadi
    try:
        chat = await asyncio.wait_for(bot.get_chat(user.chat_id), 4)
        if chat.username != user.username:
            user.username = chat.username
            await s.commit()
    except Exception:
        pass
    return {"user": user_dict(user), "motivation": rash.motivation(user.lang, "gen", salt=user.id),
            "bot_username": BOT_USERNAME}


class ProfileIn(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    age: Optional[int] = None
    republic: Optional[str] = None
    region: Optional[str] = None
    district: Optional[str] = None
    lang: Optional[str] = None


@router.put("/me")
async def update_me(body: ProfileIn, user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    for f in ("first_name", "last_name", "republic", "region", "district"):
        v = getattr(body, f)
        if v is not None:
            v = v.strip()
            if not 2 <= len(v) <= 80:
                raise HTTPException(400, f"bad_{f}")
            setattr(user, f, v)
    if body.age is not None:
        if not 5 <= body.age <= 99:
            raise HTTPException(400, "bad_age")
        user.age = body.age
    if body.lang in ("uz", "ru", "en"):
        user.lang = body.lang
    await s.commit()
    return {"user": user_dict(user)}


@router.post("/me/selfie")
async def upload_selfie(file: UploadFile = File(...), user: User = Depends(current_user),
                        s: AsyncSession = Depends(get_session)):
    raw = await file.read()
    try:
        img = Image.open(BytesIO(raw)).convert("RGB")
    except Exception:
        raise HTTPException(400, "bad_image")
    img.thumbnail((1000, 1000))
    rel = f"selfies/{user.chat_id}_{uuid.uuid4().hex[:8]}.jpg"
    img.save(UPLOAD_DIR / rel, "JPEG", quality=88)
    old = user.selfie
    user.selfie = rel
    await s.commit()
    if old:
        (UPLOAD_DIR / old).unlink(missing_ok=True)
    return {"user": user_dict(user)}


# ------------------------------------------------------------------ dashboard va yangiliklar
def news_dict(n: News) -> dict:
    return {"id": n.id, "title": n.title, "text": n.text, "media_type": n.media_type,
            "media_url": media_url(n.media_path), "created_at": iso(n.created_at)}


@router.get("/news")
async def news_list(user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    rows = (await s.scalars(select(News).order_by(News.created_at.desc()).limit(50))).all()
    return [news_dict(n) for n in rows]


@router.get("/dashboard")
async def dashboard(user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    rows = (await s.execute(select(Attempt, Test).join(Test, Test.id == Attempt.test_id)
                            .where(Attempt.user_id == user.id).order_by(Attempt.started_at.desc()))).all()
    graded = [(a, t) for a, t in rows if a.status == "graded"]
    pcts = [a.percent or 0 for a, _ in graded]
    active = (await s.scalars(select(Test).where(Test.status == "active").order_by(Test.started_at.desc()))).all()
    done_ids = {a.test_id for a, _ in rows}
    news = (await s.scalars(select(News).order_by(News.created_at.desc()).limit(20))).all()
    best = max(graded, key=lambda x: x[0].percent or 0, default=None)
    return {
        "stats": {"tests": len(rows), "graded": len(graded), "best": max(pcts) if pcts else None,
                  "avg": round(sum(pcts) / len(pcts), 1) if pcts else None,
                  "certs": sum(1 for a, _ in graded if a.level), "best_level": best[0].level if best else None},
        "motivation": rash.motivation(user.lang, "gen", salt=user.id),
        "active_tests": [{**test_dict(t), "done": t.id in done_ids} for t in active],
        "recent": [attempt_item(a, t) for a, t in rows[:4]],
        "news": [news_dict(n) for n in news],
    }


# ------------------------------------------------------------------ testlar
@router.get("/tests/check/{code}")
async def check_test(code: str, user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    t = await s.scalar(select(Test).where(Test.code == code.strip()))
    if not t:
        return {"state": "not_found"}
    if t.status != "active" or time_left(t) == 0:
        return {"state": "inactive", "code": t.code}
    a = await s.scalar(select(Attempt).where(Attempt.user_id == user.id, Attempt.test_id == t.id))
    return {"state": "active", "test": test_dict(t), "attempt": {"id": a.id, "status": a.status} if a else None}


def attempt_payload(a: Attempt, t: Test) -> dict:
    return {"id": a.id, "status": a.status, "answers": a.answers or {}, "time_left": time_left(t),
            "test": {"code": t.code, "title": t.title, "pdf_url": media_url(t.pdf_path), "duration_min": t.duration_min}}


@router.post("/tests/{code}/start")
async def start_test(code: str, user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    if not user.registered:
        raise HTTPException(403, "not_registered")
    t = await s.scalar(select(Test).where(Test.code == code.strip()))
    if not t:
        raise HTTPException(404, "not_found")
    if t.status != "active" or time_left(t) == 0:
        raise HTTPException(409, "inactive")
    a = await s.scalar(select(Attempt).where(Attempt.user_id == user.id, Attempt.test_id == t.id))
    if a and a.status != "in_progress":
        raise HTTPException(409, "already_submitted")
    if not a:
        a = Attempt(user_id=user.id, test_id=t.id, answers={})
        s.add(a)
        await s.commit()
    return attempt_payload(a, t)


class AnswerIn(BaseModel):
    q: int
    value: str
    part: Optional[str] = None


@router.post("/attempts/{attempt_id}/answer")
async def answer(attempt_id: int, body: AnswerIn, user: User = Depends(current_user),
                 s: AsyncSession = Depends(get_session)):
    a, t = await my_attempt(s, user, attempt_id)
    if a.user_id != user.id:
        raise HTTPException(403, "forbidden")
    if a.status != "in_progress" or t.status != "active":
        raise HTTPException(409, "closed")
    if time_left(t) == 0:
        raise HTTPException(409, "expired")
    q, ans = body.q, dict(a.answers or {})
    if 1 <= q <= 35:
        v = body.value.strip().upper()
        if len(v) != 1 or v not in ("ABCD" if q <= 32 else "ABCDEF"):
            raise HTTPException(400, "bad_value")
        if str(q) in ans:
            raise HTTPException(409, "locked")  # bitta variant belgilangach o'zgartirib bo'lmaydi
        ans[str(q)] = v
    elif 36 <= q <= 45:
        part = (body.part or "").lower()
        v = body.value.strip()
        if part not in ("a", "b") or not v or len(v) > 30:
            raise HTTPException(400, "bad_value")
        cur = dict(ans.get(str(q)) or {})
        if part in cur:
            raise HTTPException(409, "locked")
        cur[part] = v
        ans[str(q)] = cur
    else:
        raise HTTPException(400, "bad_question")
    a.answers = ans
    await s.commit()
    return {"answers": ans}


@router.post("/attempts/{attempt_id}/finish")
async def finish_attempt(attempt_id: int, user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    a, t = await my_attempt(s, user, attempt_id)
    if a.user_id != user.id:
        raise HTTPException(403, "forbidden")
    if a.status == "in_progress":
        a.status = "submitted"
        a.submitted_at = utcnow()
        await s.commit()
    return {"ok": True, "status": a.status}


# ------------------------------------------------------------------ natijalar va sertifikatlar
@router.get("/results")
async def results(user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    rows = (await s.execute(select(Attempt, Test).join(Test, Test.id == Attempt.test_id)
                            .where(Attempt.user_id == user.id).order_by(Attempt.started_at.desc()))).all()
    return [attempt_item(a, t) for a, t in rows]


@router.get("/results/{attempt_id}")
async def result_detail(attempt_id: int, user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    a, t = await my_attempt(s, user, attempt_id)
    if a.status != "graded":
        raise HTTPException(409, "pending")
    owner = await s.get(User, a.user_id)
    return {**attempt_item(a, t), "score": a.score, "max_score": a.max_score, "theta": a.theta,
            "total_questions": 45, "details": a.details or [],
            "motivation": rash.motivation(owner.lang, "good" if a.level else "low", salt=a.id),
            "issued": (t.finished_at or utcnow()).strftime("%d.%m.%Y"),
            "expires": rash.add_years((t.finished_at or utcnow()).date(), 3).strftime("%d.%m.%Y") if a.level else None}


@router.get("/certificates")
async def certificates(user: User = Depends(current_user), s: AsyncSession = Depends(get_session)):
    rows = (await s.execute(select(Attempt, Test).join(Test, Test.id == Attempt.test_id)
                            .where(Attempt.user_id == user.id, Attempt.status == "graded", Attempt.level != "")
                            .order_by(Attempt.started_at.desc()))).all()
    out = []
    for a, t in rows:
        d0 = (t.finished_at or utcnow()).date()
        out.append({**attempt_item(a, t), "number": f"BRM-{t.code}-{a.id:05d}", "issued": d0.strftime("%d.%m.%Y"),
                    "expires": rash.add_years(d0, 3).strftime("%d.%m.%Y")})
    return out


@router.get("/certificates/{attempt_id}/image")
async def certificate_image(attempt_id: int, download: int = 0, user: User = Depends(current_user),
                            s: AsyncSession = Depends(get_session)):
    a, t = await my_attempt(s, user, attempt_id)
    if a.status != "graded" or not a.level:
        raise HTTPException(404, "no_certificate")
    owner = await s.get(User, a.user_id)
    path = await make_cert(s, a, t, owner)
    return FileResponse(path, media_type="image/png",
                        filename=f"sertifikat_{t.code}.png" if download else None)

