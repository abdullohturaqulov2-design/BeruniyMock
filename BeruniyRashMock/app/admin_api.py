"""Admin panel (Mini App) uchun REST API - faqat adminlar."""
from __future__ import annotations

import asyncio
import json
import re
import uuid
from datetime import timedelta
from io import BytesIO
from typing import Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from fastapi.responses import Response
from PIL import Image
from pydantic import BaseModel
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from . import rash, reports
from .api import attempt_item, cert_data, news_dict, template_file
from .certificate import render_certificate
from .config import ADMIN_IDS, TEST_DURATION_MIN, UPLOAD_DIR
from .db import Attempt, News, Test, User, get_setting, iso, set_setting, utcnow
from .deps import admin_user, get_session, test_dict, user_dict
from .services import (admin_chat_ids, broadcast_news, broadcast_pdf, broadcast_test_start, finish_test, full_name,
                       leaderboard, media_url, set_commands, spawn)

router = APIRouter(prefix="/api/admin")


# ------------------------------------------------------------------ yordamchilar
async def save_upload(f: UploadFile, folder: str, exts: tuple, max_mb: int = 60) -> str:
    name = (f.filename or "").lower()
    ext = "." + name.rsplit(".", 1)[-1] if "." in name else ""
    if ext not in exts:
        raise HTTPException(400, "bad_file_type")
    data = await f.read()
    if len(data) > max_mb * 1024 * 1024:
        raise HTTPException(413, "too_large")
    rel = f"{folder}/{uuid.uuid4().hex}{ext}"
    (UPLOAD_DIR / rel).write_bytes(data)
    return rel


def validate_key(raw: dict) -> dict:
    out: dict = {}
    for q in range(1, 46):
        v = raw.get(str(q))
        if q <= 32:
            if not isinstance(v, str) or v.upper() not in list("ABCD"):
                raise HTTPException(400, f"bad_answer_{q}")
            out[str(q)] = v.upper()
        elif q <= 35:
            if not isinstance(v, str) or v.upper() not in list("ABCDEF"):
                raise HTTPException(400, f"bad_answer_{q}")
            out[str(q)] = v.upper()
        else:
            if not isinstance(v, dict):
                raise HTTPException(400, f"bad_answer_{q}")
            a, b = str(v.get("a", "")).strip(), str(v.get("b", "")).strip()
            if not a or not b or len(a) > 120 or len(b) > 120:
                raise HTTPException(400, f"bad_answer_{q}")
            out[str(q)] = {"a": a, "b": b}
    return out


# ------------------------------------------------------------------ dashboard
@router.get("/dashboard")
async def dashboard(me: User = Depends(admin_user), s: AsyncSession = Depends(get_session)):
    users = (await s.scalar(select(func.count()).select_from(User).where(User.registered == True))) or 0  # noqa: E712
    tests = (await s.scalar(select(func.count()).select_from(Test))) or 0
    active = (await s.scalar(select(func.count()).select_from(Test).where(Test.status == "active"))) or 0
    atts = (await s.scalar(select(func.count()).select_from(Attempt))) or 0
    certs = (await s.scalar(select(func.count()).select_from(Attempt).where(Attempt.level != ""))) or 0
    since = utcnow().replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=6)
    dates = (await s.scalars(select(User.created_at).where(User.created_at >= since, User.registered == True))).all()  # noqa: E712
    chart = []
    for i in range(7):
        d = (since + timedelta(days=i)).date()
        chart.append({"date": d.strftime("%d.%m"), "count": sum(1 for x in dates if x.date() == d)})
    news = (await s.scalars(select(News).order_by(News.created_at.desc()).limit(20))).all()
    act = (await s.scalars(select(Test).where(Test.status == "active"))).all()
    return {"stats": {"users": users, "tests": tests, "active": active, "attempts": atts, "certs": certs},
            "chart": chart, "news": [news_dict(n) for n in news], "active_tests": [test_dict(t) for t in act]}


@router.post("/news")
async def create_news(title: str = Form(...), text: str = Form(""), notify: bool = Form(False),
                      media: Optional[UploadFile] = File(None), s: AsyncSession = Depends(get_session)):
    title, text = title.strip(), text.strip()
    if not title and not text and not (media and media.filename):
        raise HTTPException(400, "empty")
    mtype, path = "none", None
    if media and media.filename:
        ext = media.filename.lower().rsplit(".", 1)[-1]
        if ext in ("jpg", "jpeg", "png", "webp", "gif"):
            mtype = "image"
            path = await save_upload(media, "news", (".jpg", ".jpeg", ".png", ".webp", ".gif"), 20)
        elif ext in ("mp4", "webm", "mov"):
            mtype = "video"
            path = await save_upload(media, "news", (".mp4", ".webm", ".mov"), 49)
        else:
            raise HTTPException(400, "bad_file_type")
    n = News(title=title[:200], text=text, media_type=mtype, media_path=path)
    s.add(n)
    await s.commit()
    if notify:
        spawn(broadcast_news(n.id))
    return news_dict(n)


@router.delete("/news/{news_id}")
async def delete_news(news_id: int, s: AsyncSession = Depends(get_session)):
    n = await s.get(News, news_id)
    if n:
        if n.media_path:
            (UPLOAD_DIR / n.media_path).unlink(missing_ok=True)
        await s.delete(n)
        await s.commit()
    return {"ok": True}


# ------------------------------------------------------------------ testlar
@router.get("/tests")
async def tests_list(s: AsyncSession = Depends(get_session)):
    rows = (await s.scalars(select(Test).order_by(Test.started_at.desc()))).all()
    cnt = dict((await s.execute(select(Attempt.test_id, func.count()).group_by(Attempt.test_id))).all())
    now = utcnow()
    return [{**test_dict(t), "participants": cnt.get(t.id, 0),
             "elapsed_sec": int(((t.finished_at if t.status == "finished" and t.finished_at else now) - t.started_at).total_seconds())}
            for t in rows]


@router.post("/tests")
async def create_test(code: str = Form(...), title: str = Form(""), answers: str = Form(...),
                      pdf: Optional[UploadFile] = File(None), me: User = Depends(admin_user),
                      s: AsyncSession = Depends(get_session)):
    code = code.strip()
    if not re.fullmatch(r"\d{3,10}", code):
        raise HTTPException(400, "code_digits")
    if await s.scalar(select(Test).where(Test.code == code)):
        raise HTTPException(409, "code_exists")
    try:
        key = validate_key(json.loads(answers))
    except json.JSONDecodeError:
        raise HTTPException(400, "bad_json")
    pdf_path = await save_upload(pdf, "pdfs", (".pdf",)) if pdf and pdf.filename else None
    dur = int(await get_setting(s, "duration_min", str(TEST_DURATION_MIN)) or TEST_DURATION_MIN)
    t = Test(code=code, title=title.strip()[:200], answers=key, pdf_path=pdf_path, duration_min=dur,
             created_by=me.id, status="active", started_at=utcnow())
    s.add(t)
    await s.commit()
    spawn(broadcast_test_start(t.id))  # foydalanuvchilarga xabar (+ PDF bo'lsa PDF)
    return test_dict(t)


@router.get("/tests/{test_id}")
async def test_detail(test_id: int, s: AsyncSession = Depends(get_session)):
    t = await s.get(Test, test_id)
    if not t:
        raise HTTPException(404)
    return {**test_dict(t), "answers": t.answers}


@router.post("/tests/{test_id}/finish")
async def test_finish(test_id: int):
    ok = await finish_test(test_id)
    if not ok:
        raise HTTPException(409, "not_active")
    return {"ok": True}


@router.post("/tests/{test_id}/pdf")
async def test_pdf(test_id: int, pdf: UploadFile = File(...), s: AsyncSession = Depends(get_session)):
    t = await s.get(Test, test_id)
    if not t:
        raise HTTPException(404)
    old = t.pdf_path
    t.pdf_path = await save_upload(pdf, "pdfs", (".pdf",))
    t.pdf_file_id = None
    await s.commit()
    if old:
        (UPLOAD_DIR / old).unlink(missing_ok=True)
    spawn(broadcast_pdf(t.id))  # test faol bo'lsa ham, yakunlangan bo'lsa ham test kodi bilan yuboriladi
    return test_dict(t)


@router.get("/tests/{test_id}/results")
async def test_results(test_id: int, s: AsyncSession = Depends(get_session)):
    t = await s.get(Test, test_id)
    if not t:
        raise HTTPException(404)
    return {"test": test_dict(t), "rows": await leaderboard(s, test_id)}


@router.get("/tests/{test_id}/report")
async def test_report(test_id: int, s: AsyncSession = Depends(get_session)):
    t = await s.get(Test, test_id)
    if not t:
        raise HTTPException(404)
    rows = await leaderboard(s, test_id)
    pdf = await asyncio.to_thread(reports.build_report, {
        "code": t.code, "title": t.title, "started": (iso(t.started_at) or "")[:16].replace("T", " "),
        "finished": (iso(t.finished_at) or "-")[:16].replace("T", " ")}, rows)
    return Response(pdf, media_type="application/pdf",
                    headers={"Content-Disposition": f'attachment; filename="test_{t.code}.pdf"'})


# ------------------------------------------------------------------ foydalanuvchilar
async def _aggregate(s: AsyncSession) -> dict:
    rows = (await s.execute(
        select(Attempt.user_id, func.count(), func.avg(Attempt.percent), func.max(Attempt.percent))
        .where(Attempt.status == "graded").group_by(Attempt.user_id))).all()
    allc = dict((await s.execute(select(Attempt.user_id, func.count()).group_by(Attempt.user_id))).all())
    agg = {uid: {"graded": c, "avg": round(float(av or 0), 1), "best": round(float(mx or 0), 1)} for uid, c, av, mx in rows}
    order = sorted(agg.items(), key=lambda kv: (-kv[1]["avg"], -kv[1]["graded"]))
    for i, (uid, v) in enumerate(order, 1):
        v["overall_rank"] = i
    for uid, c in allc.items():
        agg.setdefault(uid, {"graded": 0, "avg": 0, "best": 0, "overall_rank": None})["tests"] = c
    return agg


@router.get("/users")
async def users_list(q: str = "", s: AsyncSession = Depends(get_session)):
    stmt = select(User).where(User.registered == True).order_by(User.created_at.desc())  # noqa: E712
    if q.strip():
        like = f"%{q.strip()}%"
        stmt = stmt.where(or_(User.first_name.ilike(like), User.last_name.ilike(like), User.username.ilike(like),
                              User.phone.ilike(like), User.region.ilike(like), User.district.ilike(like)))
    users = (await s.scalars(stmt.limit(1000))).all()
    agg = await _aggregate(s)
    total = (await s.scalar(select(func.count()).select_from(User).where(User.registered == True))) or 0  # noqa: E712
    out = []
    for u in users:
        a = agg.get(u.id, {})
        out.append({**user_dict(u), "name": full_name(u), "tests": a.get("tests", 0), "graded": a.get("graded", 0),
                    "avg": a.get("avg"), "best": a.get("best"), "overall_rank": a.get("overall_rank")})
    return {"total": total, "users": out}


@router.get("/users/{user_id}")
async def user_detail(user_id: int, s: AsyncSession = Depends(get_session)):
    u = await s.get(User, user_id)
    if not u:
        raise HTTPException(404)
    rows = (await s.execute(select(Attempt, Test).join(Test, Test.id == Attempt.test_id)
                            .where(Attempt.user_id == u.id).order_by(Attempt.started_at.desc()))).all()
    agg = (await _aggregate(s)).get(u.id, {})
    return {"user": user_dict(u), "name": full_name(u), "agg": agg, "attempts": [attempt_item(a, t) for a, t in rows]}


# ------------------------------------------------------------------ sozlamalar
async def _admins(s: AsyncSession) -> list[dict]:
    rows = (await s.scalars(select(User).where(User.is_admin == True))).all()  # noqa: E712
    have = {u.chat_id for u in rows}
    out = [{"id": u.id, "chat_id": u.chat_id, "name": full_name(u), "username": u.username, "env": u.chat_id in ADMIN_IDS} for u in rows]
    out += [{"id": None, "chat_id": c, "name": str(c), "username": None, "env": True} for c in ADMIN_IDS if c not in have]
    return out


@router.get("/settings")
async def get_settings(me: User = Depends(admin_user), s: AsyncSession = Depends(get_session)):
    tpl = await get_setting(s, "cert_template", "")
    return {"default_lang": await get_setting(s, "default_lang", "uz"),
            "duration_min": int(await get_setting(s, "duration_min", str(TEST_DURATION_MIN))),
            "admin_lang": me.lang, "cert_template": media_url(tpl) if tpl else None, "admins": await _admins(s),
            "me": me.id}


class SettingsIn(BaseModel):
    default_lang: Optional[str] = None
    duration_min: Optional[int] = None
    admin_lang: Optional[str] = None


@router.put("/settings")
async def put_settings(body: SettingsIn, me: User = Depends(admin_user), s: AsyncSession = Depends(get_session)):
    if body.default_lang in ("uz", "ru", "en"):
        await set_setting(s, "default_lang", body.default_lang)
    if body.duration_min is not None:
        if not 10 <= body.duration_min <= 600:
            raise HTTPException(400, "bad_duration")
        await set_setting(s, "duration_min", str(body.duration_min))
    if body.admin_lang in ("uz", "ru", "en"):
        me.lang = body.admin_lang
        await s.commit()
    return {"ok": True}


class AdminIn(BaseModel):
    chat_id: int


@router.post("/admins")
async def add_admin(body: AdminIn, s: AsyncSession = Depends(get_session)):
    u = await s.scalar(select(User).where(User.chat_id == body.chat_id))
    if not u:
        u = User(chat_id=body.chat_id, lang=await get_setting(s, "default_lang", "uz") or "uz")
        s.add(u)
    u.is_admin = True
    await s.commit()
    await set_commands(body.chat_id, True)  # /admin buyrug'i faqat adminlarga ko'rinadi
    return {"admins": await _admins(s)}


@router.delete("/admins/{chat_id}")
async def remove_admin(chat_id: int, me: User = Depends(admin_user), s: AsyncSession = Depends(get_session)):
    if chat_id in ADMIN_IDS or chat_id == me.chat_id:
        raise HTTPException(400, "cannot_remove")
    u = await s.scalar(select(User).where(User.chat_id == chat_id))
    if u:
        u.is_admin = False
        await s.commit()
    await set_commands(chat_id, False)
    return {"admins": await _admins(s)}


@router.post("/settings/certificate-template")
async def upload_template(file: UploadFile = File(...), s: AsyncSession = Depends(get_session)):
    raw = await file.read()
    try:
        img = Image.open(BytesIO(raw)).convert("RGB")
    except Exception:
        raise HTTPException(400, "bad_image")
    if img.width > 3200:
        img = img.resize((3200, int(img.height * 3200 / img.width)))
    rel = f"templates/{uuid.uuid4().hex}.png"
    img.save(UPLOAD_DIR / rel, "PNG")
    old = await get_setting(s, "cert_template", "")
    await set_setting(s, "cert_template", rel)
    await set_setting(s, "cert_version", str(int(await get_setting(s, "cert_version", "0")) + 1))
    if old:
        (UPLOAD_DIR / old).unlink(missing_ok=True)
    return {"cert_template": media_url(rel)}


@router.delete("/settings/certificate-template")
async def reset_template(s: AsyncSession = Depends(get_session)):
    await set_setting(s, "cert_template", "")
    await set_setting(s, "cert_version", str(int(await get_setting(s, "cert_version", "0")) + 1))
    return {"cert_template": None}


@router.get("/settings/certificate-preview")
async def cert_preview(me: User = Depends(admin_user), s: AsyncSession = Depends(get_session)):
    tpl = await get_setting(s, "cert_template", "")
    fake_t = Test(code="123456", title="Namuna", answers={}, finished_at=utcnow())
    fake_a = Attempt(id=1, user_id=me.id, test_id=0, level="A+", percent=78.4)
    data = cert_data(me, fake_t, fake_a)
    if not me.first_name:
        data["name"] = "ALISHER NAVOIYLAR"
    png = await asyncio.to_thread(render_certificate, template_file(tpl), data,
                                  (UPLOAD_DIR / me.selfie) if me.selfie else None)
    return Response(png, media_type="image/png")
