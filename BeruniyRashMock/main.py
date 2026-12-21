"""BeruniyRashMock - bot + Mini App serverini bitta jarayonda ishga tushiradi.

Ishga tushirish:   python main.py
"""
import asyncio
import logging
import sys

import uvicorn
from aiogram import Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.bot_handlers import router
from app.config import BOT_TOKEN, HOST, PORT, WEBAPP_URL
from app.db import init_db
from app.loader import bot
from app.services import set_commands, watcher
from app.web import app as web_app

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("main")


async def main() -> None:
    if not BOT_TOKEN:
        log.error("BOT_TOKEN topilmadi! .env faylini to'ldiring (.env.example dan nusxa oling).")
        sys.exit(1)
    if not WEBAPP_URL.startswith("https://"):
        log.warning("WEBAPP_URL https:// bilan boshlanmaydi - Mini App tugmalari ishlamaydi!")
    await init_db()

    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(router)

    server = uvicorn.Server(uvicorn.Config(web_app, host=HOST, port=PORT, log_level="info"))
    me = await bot.get_me()
    log.info("Bot ishga tushdi: @%s", me.username)
    await set_commands()  # /start hammaga, /admin faqat adminlarga

    await asyncio.gather(
        server.serve(),
        dp.start_polling(bot, handle_signals=False, allowed_updates=["message", "callback_query"]),
        watcher(),
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        pass
