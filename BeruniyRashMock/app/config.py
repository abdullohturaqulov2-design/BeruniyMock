"""Barcha sozlamalar .env faylidan o'qiladi."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _ids(value: str) -> set[int]:
    out = set()
    for part in value.replace(";", ",").split(","):
        part = part.strip()
        if part.lstrip("-").isdigit():
            out.add(int(part))
    return out


BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
BOT_USERNAME = os.getenv("BOT_USERNAME", "BeruniyRashMock_bot").strip().lstrip("@")
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip().rstrip("/")
ADMIN_IDS = _ids(os.getenv("ADMIN_IDS", ""))
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8080"))

CENTER_NAME = os.getenv("CENTER_NAME", "Beruniy o'quv markazi")
CENTER_ADDRESS = os.getenv("CENTER_ADDRESS", "Qarshi, O'zbekiston")
CENTER_LAT = float(os.getenv("CENTER_LAT", "38.8504066,"))
CENTER_LON = float(os.getenv("CENTER_LON", "65.8110387"))
TEST_DURATION_MIN = int(os.getenv("TEST_DURATION_MIN", "90"))

DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
WEBAPP_DIR = BASE_DIR / "webapp"
FONT_DIR = BASE_DIR / "assets" / "fonts"
for _sub in ("selfies", "news", "pdfs", "certs", "templates"):
    (UPLOAD_DIR / _sub).mkdir(parents=True, exist_ok=True)

_db = os.getenv("DATABASE_URL", "").strip()
if not _db:
    _db = f"sqlite+aiosqlite:///{(DATA_DIR / 'app.db').as_posix()}"
elif _db.startswith("postgres://"):
    _db = _db.replace("postgres://", "postgresql+asyncpg://", 1)
elif _db.startswith("postgresql://"):
    _db = _db.replace("postgresql://", "postgresql+asyncpg://", 1)
DATABASE_URL = _db


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_GRADER_MODEL = os.getenv("GEMINI_GRADER_MODEL", "gemini-2.5-flash").strip()