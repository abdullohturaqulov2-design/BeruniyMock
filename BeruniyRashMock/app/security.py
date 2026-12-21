"""Mini App autentifikatsiyasi.

1) Telegram initData (inline tugma / menu orqali ochilganda) - rasmiy HMAC tekshiruv.
2) Imzolangan token (reply-keyboard web_app tugmasida initData bo'lmaydi, shuning uchun
   bot URL ga chat_id.imzo tokenini qo'shib beradi).
"""
import hashlib
import hmac
import json
import time
from typing import Optional
from urllib.parse import parse_qsl

from .config import BOT_TOKEN

_SECRET = hashlib.sha256(b"beruniy-rash-mock:" + BOT_TOKEN.encode()).digest()


def _sig(chat_id: int) -> str:
    return hmac.new(_SECRET, str(chat_id).encode(), hashlib.sha256).hexdigest()[:40]


def token_for(chat_id: int) -> str:
    return f"{chat_id}.{_sig(chat_id)}"


def verify_token(token: str) -> Optional[int]:
    try:
        cid, sig = token.split(".", 1)
        if hmac.compare_digest(_sig(int(cid)), sig):
            return int(cid)
    except Exception:
        pass
    return None


def verify_init_data(init_data: str, max_age: int = 3 * 86400) -> Optional[dict]:
    try:
        pairs = dict(parse_qsl(init_data, keep_blank_values=True))
        got = pairs.pop("hash", None)
        if not got:
            return None
        check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
        secret = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
        calc = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(calc, got):
            return None
        if max_age and time.time() - int(pairs.get("auth_date", "0")) > max_age:
            return None
        if "user" in pairs:
            pairs["user"] = json.loads(pairs["user"])
        return pairs
    except Exception:
        return None
