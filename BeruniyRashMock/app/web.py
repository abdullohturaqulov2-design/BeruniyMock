"""FastAPI ilovasi: API + Mini App sahifalari + yuklangan fayllar."""
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .admin_api import router as admin_router
from .api import router as user_router
from .config import UPLOAD_DIR, WEBAPP_DIR

app = FastAPI(title="BeruniyRashMock", docs_url=None, redoc_url=None)
app.include_router(user_router)
app.include_router(admin_router)
app.mount("/media", StaticFiles(directory=UPLOAD_DIR), name="media")
app.mount("/static", StaticFiles(directory=WEBAPP_DIR / "static"), name="static")

NO_CACHE = {"Cache-Control": "no-store"}


@app.get("/app")
async def user_app():
    return FileResponse(WEBAPP_DIR / "user" / "index.html", headers=NO_CACHE)


@app.get("/admin-app")
async def admin_app():
    return FileResponse(WEBAPP_DIR / "admin" / "index.html", headers=NO_CACHE)


@app.get("/health")
async def health():
    return {"ok": True}


@app.get("/")
async def root():
    return {"name": "BeruniyRashMock", "app": "/app", "admin": "/admin-app"}
