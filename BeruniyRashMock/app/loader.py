from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from .config import BOT_TOKEN

# Token bo'lmasa ham modul import qilinaversin (testlar uchun); main.py tokenni tekshiradi.
bot = Bot(token=BOT_TOKEN or "123456:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
          default=DefaultBotProperties(parse_mode=ParseMode.HTML))
