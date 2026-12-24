"""Bot va API uchun umumiy xizmatlar: test yakunlash, xabar tarqatish, hisobotlar."""
from __future__ import annotations

import asyncio
import html
import logging
from datetime import timedelta
from typing import Optional
from urllib.parse import urlencode

from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError, TelegramRetryAfter
from aiogram.types import (BotCommand, BotCommandScopeChat, BotCommandScopeDefault, BufferedInputFile, FSInputFile,
                           InlineKeyboardButton, InlineKeyboardMarkup, MenuButtonCommands, WebAppInfo)
from sqlalchemy import select

from . import rash, reports
from .config import ADMIN_IDS, UPLOAD_DIR, WEBAPP_URL
from .db import Attempt, News, Session, Test, User, iso, utcnow
from .loader import bot
from .security import token_for
from .texts import tr


from io import BytesIO
from .config import GEMINI_API_KEY, GEMINI_GRADER_MODEL


from . import certificate
from .supabase_storage import supabase_enabled, upload_certificate_to_supabase


log = logging.getLogger("services")
_tasks: set = set()


def spawn(coro) -> None:
    t = asyncio.create_task(coro)
    _tasks.add(t)
    t.add_done_callback(_tasks.discard)


async def safe(fn, *a, **kw):
    for _ in range(3):
        try:
            return await fn(*a, **kw)
        except TelegramRetryAfter as e:
            await asyncio.sleep(e.retry_after + 1)
        except (TelegramForbiddenError, TelegramBadRequest) as e:
            log.debug("telegram rad etdi: %s", e)
            return None
        except Exception as e:  # noqa
            log.warning("yuborishda xato: %s", e)
            return None
    return None


def webapp_ok() -> bool:
    return WEBAPP_URL.startswith("https://")


def webapp_url(path: str, chat_id: Optional[int] = None, **params) -> str:
    q = {k: v for k, v in params.items() if v is not None}
    if chat_id:
        q["t"] = token_for(chat_id)
    return f"{WEBAPP_URL}{path}" + (("?" + urlencode(q)) if q else "")


def inline_web(text: str, url: str) -> Optional[InlineKeyboardMarkup]:
    if not webapp_ok():
        return None
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=text, web_app=WebAppInfo(url=url))]])


def full_name(u: User) -> str:
    n = f"{u.first_name or ''} {u.last_name or ''}".strip()
    return n or (f"@{u.username}" if u.username else str(u.chat_id))


DEFAULT_AVATAR_URL = "/static/default-avatar.png"

def media_url(rel: Optional[str]) -> str:
    if not rel:
        return DEFAULT_AVATAR_URL
    if rel.startswith(("http://", "https://", "/")):
        return rel
    return f"/media/{rel.lstrip('/')}"



def esc(s) -> str:
    return html.escape(str(s or ""))


async def admin_chat_ids(s) -> list[int]:
    ids = set(ADMIN_IDS)
    ids.update((await s.scalars(select(User.chat_id).where(User.is_admin == True))).all())  # noqa: E712
    return sorted(ids)


# ------------------------------------------------------------------ buyruqlar menyusi
async def set_commands(chat_id: Optional[int] = None, admin: bool = True) -> None:
    start = BotCommand(command="start", description="Botni ishga tushirish")
    adm = BotCommand(command="admin", description="Admin panel (faqat adminlar)")
    if chat_id is None:
        await safe(bot.set_my_commands, [start], scope=BotCommandScopeDefault())
        await safe(bot.set_chat_menu_button, menu_button=MenuButtonCommands())
        async with Session() as s:
            ids = await admin_chat_ids(s)
        for i in ids:
            await safe(bot.set_my_commands, [start, adm], scope=BotCommandScopeChat(chat_id=i))
    elif admin:
        await safe(bot.set_my_commands, [start, adm], scope=BotCommandScopeChat(chat_id=chat_id))
    else:
        await safe(bot.delete_my_commands, scope=BotCommandScopeChat(chat_id=chat_id))


# ------------------------------------------------------------------ natijalar jadvali
async def leaderboard(s, test_id: int) -> list[dict]:
    rows = (await s.execute(
        select(Attempt, User).join(User, User.id == Attempt.user_id)
        .where(Attempt.test_id == test_id, Attempt.status == "graded").order_by(Attempt.rank))).all()
    out = []
    for a, u in rows:
        sec = int(((a.submitted_at or a.started_at) - a.started_at).total_seconds())
        out.append({"rank": a.rank, "attempt_id": a.id, "user_id": u.id, "name": full_name(u),
                    "username": f"@{u.username}" if u.username else "", "selfie": media_url(u.selfie),
                    "percent": a.percent or 0.0, "level": a.level or "", "correct": a.correct or 0,
                    "score": a.score, "time_sec": max(0, sec)})
    return out



async def get_or_create_attempt_certificate(attempt_id: int) -> tuple[Optional[bytes], Optional[str]]:
    async with Session() as s:
        a = await s.get(Attempt, attempt_id)
        if not a or not a.level:
            return None, None
        if a.cert_url:
            return None, a.cert_url

        u = await s.get(User, a.user_id)
        t = await s.get(Test, a.test_id)
        if not u or not t:
            return None, None

        cert_code = f"{t.code}-{u.chat_id}-{a.id}"
        payload = {
            "number": cert_code,
            "name": full_name(u),
            "familiya": u.last_name or "",
            "ism": u.first_name or "",
            "level": a.level,
            "percent": f"{(a.percent or 0):.1f}",
            "score": f"{(a.score or 0):g}",
            "issued": (a.submitted_at or utcnow()).strftime("%d.%m.%Y"),
        }
        png_bytes = await asyncio.to_thread(certificate.render_certificate, None, payload, None)

        if supabase_enabled():
            try:
                _, public_url = await upload_certificate_to_supabase(
                    data=png_bytes,
                    cert_code=cert_code,
                    ext=".png",
                    content_type="image/png",
                )
                a.cert_url = public_url
                await s.commit()
                return png_bytes, public_url
            except Exception:
                log.exception("sertifikatni supabase ga yuklashda xato")

        rel = f"certificates/{cert_code}.png"
        dest = UPLOAD_DIR / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(png_bytes)
        return png_bytes, f"/media/{rel}"



# ------------------------------------------------------------------ testni yakunlash
async def finish_test(test_id: int) -> bool:
    async with Session() as s:
        test = await s.get(Test, test_id)
        if not test or test.status != "active":
            return False
        now = utcnow()
        test.status = "finished"
        test.finished_at = now
        atts = list((await s.scalars(select(Attempt).where(Attempt.test_id == test_id))).all())
        end_limit = test.started_at + timedelta(minutes=test.duration_min)
        for a in atts:
            if a.status == "in_progress":
                a.submitted_at = min(now, end_limit)
                a.status = "submitted"
        results = await asyncio.to_thread(rash.grade_test, test.answers, [a.answers for a in atts])

        # --- 4c: Shu yerga qo'yiladi (for a, r in zip(atts, results): dan OLDIN) ---
        if GEMINI_API_KEY:
            pending_items = []
            index_map = []  # (att_idx, q, p, resp_pos, item_idx)
            for i, a in enumerate(atts):
                ans = a.answers or {}
                details = results[i]["details"]
                pos = 0
                for q in range(1, 46):
                    if q <= 35:
                        pos += 1
                    else:
                        key_q = test.answers.get(str(q)) or {}
                        u_q = ans.get(str(q)) or {}
                        det_q = next((d for d in details if d.get("q") == q), None)
                        for p in ("a", "b"):
                            u_val = u_q.get(p) if isinstance(u_q, dict) else None
                            key_val = key_q.get(p) if isinstance(key_q, dict) else None
                            part_ok = False
                            if det_q and det_q.get("type") == "open":
                                part_ok = any(x.get("part") == p and x.get("ok") for x in det_q.get("parts", []))
                            if u_val and key_val and not part_ok:
                                item_idx = len(pending_items)
                                pending_items.append({
                                    "id": item_idx,
                                    "q": q,
                                    "part": p,
                                    "key": key_val,
                                    "user": u_val,
                                })
                                index_map.append((i, q, p, pos, item_idx))
                            pos += 1

            if pending_items:
                ai_res = await asyncio.to_thread(
                    rash.gemini_check_open_parts, pending_items, GEMINI_API_KEY, GEMINI_GRADER_MODEL
                )
                if ai_res:
                    resp_vectors = []
                    for a in atts:
                        resp_i, _ = rash.score_attempt(test.answers, a.answers or {})
                        resp_vectors.append(resp_i)
                    for i, q, p, pos, _ in index_map:
                        if ai_res.get((q, p)) is True:
                            resp_vectors[i][pos] = 1
                    for i, a in enumerate(atts):
                        results[i] = rash.rebuild_result_from_resp(
                            test.answers, a.answers or {}, resp_vectors[i], results[i]["details"], results[i]["theta"]
                        )
        # --- 4c tugadi ---

        for a, r in zip(atts, results):
            a.score, a.max_score, a.theta = r["raw"], r["max"], r["theta"]
            a.percent, a.level, a.correct, a.details = r["percent"], r["level"], r["correct"], r["details"]
            a.status = "graded"
        order = sorted(atts, key=lambda a: (-(a.score or 0), ((a.submitted_at or a.started_at) - a.started_at).total_seconds()))
        for i, a in enumerate(order, 1):
            a.rank = i
        pcts = [a.percent or 0 for a in atts]
        levels: dict = {}
        for a in atts:
            levels[a.level or "-"] = levels.get(a.level or "-", 0) + 1
        test.stats = {"participants": len(atts), "avg": round(sum(pcts) / len(pcts), 1) if pcts else 0,
                      "max": max(pcts) if pcts else 0, "min": min(pcts) if pcts else 0,
                      "levels": levels, "certs": sum(1 for a in atts if a.level)}
        await s.commit()
    spawn(_notify_finish(test_id))
    return True


# async def _notify_finish(test_id: int) -> None:
#     try:
#         async with Session() as s:
#             test = await s.get(Test, test_id)
#             rows = (await s.execute(select(Attempt, User).join(User, User.id == Attempt.user_id)
#                                     .where(Attempt.test_id == test_id))).all()
#             part_ids = {u.id for _, u in rows} or {0}
#             others = (await s.execute(select(User.chat_id, User.lang).where(
#                 User.registered == True, User.id.not_in(part_ids)))).all()  # noqa: E712
#             admins = await admin_chat_ids(s)
#             lb = await leaderboard(s, test_id)
#             code, title = test.code, test.title
#             started, finished = iso(test.started_at), iso(test.finished_at)
#         n = len(rows)
#         for a, u in rows:
#             txt = tr(u.lang, "result_msg", code=code,
#                      score=f"{(a.score or 0):g}",
#                      max_score=f"{(a.max_score or rash.MAX_SCORE):g}",
#                      percent=f"{(a.percent or 0):.1f}",
#                      level=a.level or tr(u.lang, "no_level"), rank=a.rank, n=n,
#                      motivation=rash.motivation(u.lang, "good" if a.level else "low", salt=u.id))
#             await safe(bot.send_message, u.chat_id, txt,
#                        reply_markup=inline_web(tr(u.lang, "btn_results"), webapp_url("/app", tab="results")))
#             await asyncio.sleep(0.04)
#         for chat_id, lang in others:
#             await safe(bot.send_message, chat_id, tr(lang, "test_finished_all", code=code, n=n))
#             await asyncio.sleep(0.04)
#         pdf = await asyncio.to_thread(reports.build_report,
#                                       {"code": code, "title": title, "started": (started or "")[:16].replace("T", " "),
#                                        "finished": (finished or "")[:16].replace("T", " ")}, lb)
#         for cid in admins:
#             await safe(bot.send_document, cid, BufferedInputFile(pdf, filename=f"test_{code}_natijalar.pdf"),
#                        caption=f"📊 <b>{esc(code)}</b> kodli test yakunlandi.\n👥 Ishtirokchilar: <b>{n}</b>")
#     except Exception:
#         log.exception("yakunlash xabarlarida xato")




async def _notify_finish(test_id: int) -> None:
    try:
        async with Session() as s:
            test = await s.get(Test, test_id)
            if not test:
                return
            if getattr(test, "report_sent", False):
                return

            rows = (await s.execute(
                select(Attempt, User)
                .join(User, User.id == Attempt.user_id)
                .where(Attempt.test_id == test_id)
            )).all()
            part_ids = {u.id for _, u in rows} or {0}
            others = (await s.execute(
                select(User.chat_id, User.lang).where(
                    User.registered == True, User.id.not_in(part_ids)  # noqa: E712
                )
            )).all()
            admins = await admin_chat_ids(s)
            lb = await leaderboard(s, test_id)
            code, title = test.code, test.title
            started, finished = iso(test.started_at), iso(test.finished_at)

        n = len(rows)
        for a, u in rows:
            txt = tr(
                u.lang, "result_msg",
                code=code,
                score=f"{(a.score or 0):g}",
                max_score=f"{(a.max_score or rash.MAX_SCORE):g}",
                percent=f"{(a.percent or 0):.1f}",
                level=a.level or tr(u.lang, "no_level"),
                rank=a.rank,
                n=n,
                motivation=rash.motivation(u.lang, "good" if a.level else "low", salt=u.id),
            )
            await safe(
                bot.send_message, u.chat_id, txt,
                reply_markup=inline_web(tr(u.lang, "btn_results"), webapp_url("/app", tab="results")),
            )
            await asyncio.sleep(0.04)

        for chat_id, lang in others:
            await safe(bot.send_message, chat_id, tr(lang, "test_finished_all", code=code, n=n))
            await asyncio.sleep(0.04)

        pdf = await asyncio.to_thread(
            reports.build_report,
            {
                "code": code,
                "title": title,
                "started": (started or "")[:16].replace("T", " "),
                "finished": (finished or "")[:16].replace("T", " "),
            },
            lb,
        )
        sent_any = False
        for cid in admins:
            ok = await
            safe(
                bot.send_document,
                cid,
                BufferedInputFile(pdf, filename=f"test_{code}_natijalar.pdf"),
                caption=(
                    f"📊 <b>{esc(code)}</b> kodli test yakunlandi.\n"
                    f"👥 Ishtirokchilar: <b>{n}</b>"
                ),
            )
            if ok:
                sent_any = True

        # MANA SHU YERGA (2 ta izoh satri o'rniga):
        for a, u in rows:
            if not a.level:
                continue
            png_bytes, cert_link = await
            get_or_create_attempt_certificate(a.id)
            if png_bytes:
                await safe(
                    bot.send_photo,
                    u.chat_id,
                    BufferedInputFile(png_bytes, filename=f"sertifikat_{code}.png"),
                    caption=f"🏅 <b>{esc(code)}</b> — daraja: <b>{esc(a.level)}</b>",
                )
            elif cert_link:
                await safe(
                    bot.send_message,
                    u.chat_id,
                    f"🏅 Sertifikat: {cert_link}",
                )
            await asyncio.sleep(0.05)

        if sent_any and hasattr(test, "report_sent"):
            async with Session() as s:
                t = await s.get(Test, test_id)
                if t:
                    t.report_sent = True
                    await s.commit()
    except Exception:
        log.exception("yakunlash xabarlarida xato")




# ------------------------------------------------------------------ xabar tarqatish
async def _send_pdf(test_id: int, chat_id: int, lang: str, code: str, path: Optional[str], cache: dict):
    fid = cache.get("fid")
    src = fid or (FSInputFile(UPLOAD_DIR / path) if path else None)
    if not src:
        return
    msg = await safe(bot.send_document, chat_id, src, caption=tr(lang, "pdf_caption", code=esc(code)))
    if msg and not fid and msg.document:
        cache["fid"] = msg.document.file_id
        async with Session() as s:
            t = await s.get(Test, test_id)
            if t:
                t.pdf_file_id = msg.document.file_id
                await s.commit()


async def broadcast_test_start(test_id: int) -> None:
    try:
        async with Session() as s:
            t = await s.get(Test, test_id)
            users = (await s.execute(select(User.chat_id, User.lang).where(User.registered == True))).all()  # noqa: E712
            code, title, mins, pdf = t.code, t.title, t.duration_min, t.pdf_path
        cache: dict = {}
        for chat_id, lang in users:
            await safe(bot.send_message, chat_id,
                       tr(lang, "test_started", code=esc(code), title=esc(title or "—"), mins=mins),
                       reply_markup=inline_web(tr(lang, "btn_start_test"), webapp_url("/app", test=code)))
            if pdf:
                await _send_pdf(test_id, chat_id, lang, code, pdf, cache)
            await asyncio.sleep(0.05)
    except Exception:
        log.exception("test boshlanishi xabarida xato")


async def broadcast_pdf(test_id: int) -> None:
    """PDF keyinroq yuklansa (test faol yoki yakunlangan bo'lsa ham) - test kodi bilan hammaga yuboriladi."""
    try:
        async with Session() as s:
            t = await s.get(Test, test_id)
            users = (await s.execute(select(User.chat_id, User.lang).where(User.registered == True))).all()  # noqa: E712
            code, pdf = t.code, t.pdf_path
        cache: dict = {}
        for chat_id, lang in users:
            await _send_pdf(test_id, chat_id, lang, code, pdf, cache)
            await asyncio.sleep(0.05)
    except Exception:
        log.exception("pdf yuborishda xato")


async def broadcast_news(news_id: int) -> None:
    try:
        async with Session() as s:
            n = await s.get(News, news_id)
            users = (await s.execute(select(User.chat_id, User.lang).where(User.registered == True))).all()  # noqa: E712
            title, text, mtype, mpath = n.title, n.text, n.media_type, n.media_path
        fid = None
        for chat_id, lang in users:
            cap = tr(lang, "news_notice", title=esc(title), text=esc(text))[:1000]
            kb = inline_web(tr(lang, "btn_profile"), webapp_url("/app"))
            msg = None
            if mtype == "image":
                msg = await safe(bot.send_photo, chat_id, fid or FSInputFile(UPLOAD_DIR / mpath), caption=cap, reply_markup=kb)
                if msg and not fid and msg.photo:
                    fid = msg.photo[-1].file_id
            elif mtype == "video":
                msg = await safe(bot.send_video, chat_id, fid or FSInputFile(UPLOAD_DIR / mpath), caption=cap, reply_markup=kb)
                if msg and not fid and msg.video:
                    fid = msg.video.file_id
            else:
                await safe(bot.send_message, chat_id, cap, reply_markup=kb)
            await asyncio.sleep(0.05)
    except Exception:
        log.exception("yangilik tarqatishda xato")


# ------------------------------------------------------------------ avtomatik yakunlash
async def watcher() -> None:
    """Har 20 soniyada tekshiradi: 1 soat 30 daqiqa (yoki test davomiyligi) o'tgan testlar avto yakunlanadi."""
    while True:
        try:
            async with Session() as s:
                tests = (await s.scalars(select(Test).where(Test.status == "active"))).all()
                due = [t.id for t in tests if utcnow() >= t.started_at + timedelta(minutes=t.duration_min)]
            for tid in due:
                await finish_test(tid)
        except Exception:
            log.exception("watcher xatosi")
        await asyncio.sleep(20)






# ------------------------------------------------------------------ reklama va PDF
async def broadcast_ad_message(src_msg) -> tuple[int, int]:
    async with Session() as s:
        chat_ids = list((await s.scalars(select(User.chat_id).where(User.registered == True))).all())  # noqa: E712

    ok_cnt = 0
    fail_cnt = 0
    for cid in chat_ids:
        res = await safe(bot.copy_message, chat_id=cid, from_chat_id=src_msg.chat.id, message_id=src_msg.message_id)
        if res:
            ok_cnt += 1
        else:
            fail_cnt += 1
        await asyncio.sleep(0.05)
    return ok_cnt, fail_cnt


async def build_users_pdf() -> tuple[bytes, int]:
    async with Session() as s:
        users = list((await s.scalars(select(User).order_by(User.id))).all())

    def _render() -> bytes:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

        buf = BytesIO()
        doc = SimpleDocTemplate(
            buf, pagesize=landscape(A4), leftMargin=18, rightMargin=18, topMargin=18, bottomMargin=18
        )
        styles = getSampleStyleSheet()
        story = [
            Paragraph(f"Foydalanuvchilar ro'yxati (jami: {len(users)})", styles["Title"]),
            Spacer(1, 10),
        ]
        data = [["#", "Ism Familiya", "Username", "ID", "Telefon", "Hudud", "Holat"]]
        for i, u in enumerate(users, 1):
            region = ", ".join(x for x in (u.region, u.district) if x) or "—"
            data.append([
                str(i),
                full_name(u),
                f"@{u.username}" if u.username else "—",
                str(u.chat_id),
                u.phone or "—",
                region,
                "Ro'yxatda" if u.registered else "Kutilmoqda",
            ])
        tbl = Table(data, repeatRows=1)
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f4f6")]),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        story.append(tbl)
        doc.build(story)
        return buf.getvalue()

    pdf_bytes = await asyncio.to_thread(_render)
    return pdf_bytes, len(users)

