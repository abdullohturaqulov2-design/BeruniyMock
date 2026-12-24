from __future__ import annotations

import os
import uuid
from urllib.parse import quote
import httpx

SUPABASE_URL = os.getenv("SUPABASE_URL", "").rstrip("/")
SUPABASE_KEY = os.getenv("SUPABASE_SERVICE_KEY", "") or os.getenv("SUPABASE_ANON_KEY", "")
SUPABASE_BUCKET = os.getenv("SUPABASE_BUCKET", "media")


def supabase_enabled() -> bool:
    return bool(SUPABASE_URL and SUPABASE_KEY)


async def upload_to_supabase(data: bytes, filename: str = "avatar.jpg", content_type: str = "image/jpeg") -> str:
    ext = os.path.splitext(filename)[1].lower() or ".jpg"
    path = f"avatars/{uuid.uuid4().hex}{ext}"
    url = f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{quote(path, safe='/')}"
    headers = {
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "apikey": SUPABASE_KEY,
        "Content-Type": content_type,
        "x-upsert": "true",
    }
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(url, content=data, headers=headers)
        r.raise_for_status()
    return f"{SUPABASE_URL}/storage/v1/object/public/{SUPABASE_BUCKET}/{path}"


async def upload_certificate_to_supabase(
    data: bytes,
    cert_code: str,
    ext: str = ".png",
    content_type: str = "image/png",
) -> tuple[str, str]:
    clean_ext = ext if ext.startswith(".") else f".{ext}"
    path = f"certificates/{cert_code}{clean_ext}"
    url = f"{SUPABASE_URL}/storage/v1/object/{SUPABASE_BUCKET}/{quote(path, safe='/')}"
    headers = {
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "apikey": SUPABASE_KEY,
        "Content-Type": content_type,
        "x-upsert": "true",
    }
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post(url, content=data, headers=headers)
        r.raise_for_status()
    public_url = f"{SUPABASE_URL}/storage/v1/object/public/{SUPABASE_BUCKET}/{quote(path, safe='/')}"
    return path, public_url