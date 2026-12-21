"""FastAPI bog'liqliklari: sessiya, autentifikatsiya, serializatorlar."""
from __future__ import annotations

import asyncio
from datetime import timedelta
from typing import Optional

from fastapi import Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .config import ADMIN_IDS
from .db import Session, Test, User, iso, utcnow
from .security import verify_init_data, verify_token
from .services import media_url


async def get_session():
    async with Session() as s:
        yield s


async def current_user(request: Request, s: AsyncSession = Depends(get_session)) -> User:
    chat_id: Optional[int] = None
    tg_username = None
    init = request.headers.get("x-init-data")
    if init:
        d = verify_init_data(init)
        if d and isinstance(d.get("user"), dict):
            chat_id = int(d["user"]["id"])
            tg_username = d["user"].get("username")
    if chat_id is None:
        tok = request.headers.get("x-auth-token") or request.query_params.get("t")
        if tok:
            chat_id = verify_token(tok)
    if chat_id is None:
        raise HTTPException(401, "auth")
    u = await s.scalar(select(User).where(User.chat_id == chat_id))
    if not u:
        u = User(chat_id=chat_id, is_admin=chat_id in ADMIN_IDS)
        s.add(u)
        await s.commit()
    changed = False
    if chat_id in ADMIN_IDS and not u.is_admin:
        u.is_admin, changed = True, True
    if tg_username is not None and tg_username != u.username:
        u.username, changed = tg_username, True
    if changed:
        await s.commit()
    return u


async def admin_user(u: User = Depends(current_user)) -> User:
    if not u.is_admin:
        raise HTTPException(403, "admin only")
    return u


def user_dict(u: User) -> dict:
    return {"id": u.id, "chat_id": u.chat_id, "username": u.username, "first_name": u.first_name,
            "last_name": u.last_name, "age": u.age, "republic": u.republic, "region": u.region,
            "district": u.district, "phone": u.phone, "selfie": media_url(u.selfie), "lang": u.lang,
            "is_admin": u.is_admin, "registered": u.registered, "created_at": iso(u.created_at)}


def time_left(t: Test) -> int:
    end = t.started_at + timedelta(minutes=t.duration_min)
    return max(0, int((end - utcnow()).total_seconds()))


def test_dict(t: Test) -> dict:
    return {"id": t.id, "code": t.code, "title": t.title, "status": t.status, "duration_min": t.duration_min,
            "started_at": iso(t.started_at), "finished_at": iso(t.finished_at), "time_left": time_left(t) if t.status == "active" else 0,
            "has_pdf": bool(t.pdf_path), "pdf_url": media_url(t.pdf_path), "stats": t.stats}
