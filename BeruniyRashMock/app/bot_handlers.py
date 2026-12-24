"""Telegram bot: ro'yxatdan o'tish, menyu, adminga murojaat, /admin."""
from __future__ import annotations

import logging
import re
import uuid
from typing import Optional

from aiogram import F, Router
from aiogram.filters import Command, CommandStart, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, Message,
                           ReplyKeyboardMarkup, ReplyKeyboardRemove, WebAppInfo)
from sqlalchemy import select

from .config import ADMIN_IDS, CENTER_ADDRESS, CENTER_LAT, CENTER_LON, CENTER_NAME, UPLOAD_DIR
from .db import Session, User, get_setting
from .services import admin_chat_ids, esc, full_name, safe, webapp_ok, webapp_url
from .texts import LANG_NAMES, tr, all_texts


from .supabase_storage import supabase_enabled, upload_to_supabase

from aiogram.types import (BufferedInputFile, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup,
                           KeyboardButton, Message, ReplyKeyboardMarkup, ReplyKeyboardRemove, WebAppInfo)
from sqlalchemy import func, select
...
from .services import (admin_chat_ids, broadcast_ad_message, build_users_pdf, esc, full_name, safe,
                       webapp_ok, webapp_url)



log = logging.getLogger("bot")
router = Router()
LANG_BY_TEXT = {v: k for k, v in LANG_NAMES.items()}


class Reg(StatesGroup):
    lang = State()
    first_name = State()
    last_name = State()
    age = State()
    republic = State()
    region = State()
    district = State()
    phone = State()
    selfie = State()


class ChangeLang(StatesGroup):
    pick = State()


class Contact(StatesGroup):
    text = State()


class Reply(StatesGroup):
    text = State()


# ------------------------------------------------------------------ yordamchilar
async def get_user(tg) -> User:
    async with Session() as s:
        u = await s.scalar(select(User).where(User.chat_id == tg.id))
        if not u:
            u = User(chat_id=tg.id, username=tg.username, is_admin=tg.id in ADMIN_IDS,
                     lang=await get_setting(s, "default_lang", "uz") or "uz")
            s.add(u)
        else:
            u.username = tg.username  # username o'zgarsa avtomatik yangilanadi
            if tg.id in ADMIN_IDS:
                u.is_admin = True
        await s.commit()
        return u


async def update_user(chat_id: int, **fields) -> None:
    async with Session() as s:
        u = await s.scalar(select(User).where(User.chat_id == chat_id))
        for k, v in fields.items():
            setattr(u, k, v)
        await s.commit()


def lang_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=n)] for n in LANG_NAMES.values()], resize_keyboard=True)


def web_btn(text: str, path: str, chat_id: int) -> KeyboardButton:
    if webapp_ok():
        return KeyboardButton(text=text, web_app=WebAppInfo(url=webapp_url(path, chat_id)))
    return KeyboardButton(text=text)


def main_kb(u: User) -> ReplyKeyboardMarkup:
    L = u.lang
    return ReplyKeyboardMarkup(resize_keyboard=True, keyboard=[
        [web_btn(tr(L, "btn_profile"), "/app", u.chat_id)],
        [KeyboardButton(text=tr(L, "btn_lang")), KeyboardButton(text=tr(L, "btn_location"))],
        [KeyboardButton(text=tr(L, "btn_contact"))],
    ])


# def admin_kb(u: User) -> ReplyKeyboardMarkup:
#     L = u.lang
#     return ReplyKeyboardMarkup(resize_keyboard=True, keyboard=[
#         [web_btn(tr(L, "btn_admin_open"), "/admin-app", u.chat_id)],
#         [KeyboardButton(text=tr(L, "btn_main_menu"))],
#     ])


async def start_registration(m: Message, state: FSMContext, u: User) -> None:
    await state.clear()
    await state.set_state(Reg.lang)
    await m.answer(tr(u.lang, "welcome_reg", name=esc(m.from_user.first_name)), reply_markup=ReplyKeyboardRemove())
    await m.answer(tr("uz", "choose_lang"), reply_markup=lang_kb())


async def need_user(m: Message, state: FSMContext) -> Optional[User]:
    """Ro'yxatdan o'tmagan bo'lsa registratsiyani boshlaydi."""
    u = await get_user(m.from_user)
    if not u.registered:
        await start_registration(m, state, u)
        return None
    return u


# ------------------------------------------------------------------ /start va /admin
@router.message(CommandStart())
async def cmd_start(m: Message, state: FSMContext):
    await state.clear()
    u = await get_user(m.from_user)
    if not u.registered:
        return await start_registration(m, state, u)
    await m.answer(tr(u.lang, "menu"), reply_markup=main_kb(u))


@router.message(Command("admin"))
async def cmd_admin(m: Message, state: FSMContext):
    await state.clear()
    u = await get_user(m.from_user)
    if not u.is_admin:
        return await m.answer(tr(u.lang, "not_admin"))
    if not webapp_ok():
        await m.answer(tr(u.lang, "no_webapp"))
    await m.answer(tr(u.lang, "admin_hello"), reply_markup=admin_kb(u))


@router.message(F.text.in_(all_texts("btn_main_menu")))
async def main_menu(m: Message, state: FSMContext):
    await state.clear()
    u = await need_user(m, state)
    if u:
        await m.answer(tr(u.lang, "menu"), reply_markup=main_kb(u))


# ------------------------------------------------------------------ menyu tugmalari
@router.message(F.text.in_(all_texts("btn_profile")))
async def btn_profile_fallback(m: Message, state: FSMContext):
    # Faqat WEBAPP_URL sozlanmagan bo'lsa ishlaydi (aks holda tugma to'g'ridan-to'g'ri Mini App ni ochadi)
    await state.clear()
    u = await need_user(m, state)
    if u:
        await m.answer(tr(u.lang, "no_webapp"))


@router.message(F.text.in_(all_texts("btn_lang")))
async def btn_lang(m: Message, state: FSMContext):
    await state.clear()
    u = await need_user(m, state)
    if u:
        await state.set_state(ChangeLang.pick)
        await m.answer(tr(u.lang, "choose_lang"), reply_markup=lang_kb())


@router.message(F.text.in_(all_texts("btn_location")))
async def btn_location(m: Message, state: FSMContext):
    await state.clear()
    u = await need_user(m, state)
    if u:
        await m.answer(tr(u.lang, "location_note", name=esc(CENTER_NAME)))
        await m.answer_venue(latitude=CENTER_LAT, longitude=CENTER_LON, title=CENTER_NAME, address=CENTER_ADDRESS)


@router.message(F.text.in_(all_texts("btn_contact")))
async def btn_contact(m: Message, state: FSMContext):
    await state.clear()
    u = await need_user(m, state)
    if u:
        await state.set_state(Contact.text)
        await m.answer(tr(u.lang, "contact_prompt"), reply_markup=main_kb(u))


# ------------------------------------------------------------------ til tanlash (ro'yxatdan oldin va keyin)
@router.message(StateFilter(Reg.lang, ChangeLang.pick), F.text.in_(set(LANG_BY_TEXT)))
async def pick_lang(m: Message, state: FSMContext):
    lang = LANG_BY_TEXT[m.text]
    cur = await state.get_state()
    await update_user(m.from_user.id, lang=lang)
    u = await get_user(m.from_user)
    if cur == Reg.lang.state:
        await state.set_state(Reg.first_name)
        return await m.answer(tr(lang, "ask_first_name"), reply_markup=ReplyKeyboardRemove())
    await state.clear()
    await m.answer(tr(lang, "lang_set"), reply_markup=main_kb(u))


@router.message(StateFilter(Reg.lang, ChangeLang.pick))
async def pick_lang_again(m: Message):
    await m.answer(tr("uz", "choose_lang"), reply_markup=lang_kb())


# ------------------------------------------------------------------ ro'yxatdan o'tish
def _clean(t: Optional[str], lo=2, hi=40) -> Optional[str]:
    t = (t or "").strip()
    return t if lo <= len(t) <= hi else None


@router.message(Reg.first_name, F.text)
async def reg_first(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    v = _clean(m.text)
    if not v:
        return await m.answer(tr(u.lang, "bad_name"))
    await state.update_data(first_name=v[:1].upper() + v[1:])
    await state.set_state(Reg.last_name)
    await m.answer(tr(u.lang, "ask_last_name"))


@router.message(Reg.last_name, F.text)
async def reg_last(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    v = _clean(m.text)
    if not v:
        return await m.answer(tr(u.lang, "bad_name"))
    await state.update_data(last_name=v[:1].upper() + v[1:])
    await state.set_state(Reg.age)
    await m.answer(tr(u.lang, "ask_age"))


@router.message(Reg.age, F.text)
async def reg_age(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    if not (m.text or "").strip().isdigit() or not 5 <= int(m.text.strip()) <= 99:
        return await m.answer(tr(u.lang, "bad_age"))
    await state.update_data(age=int(m.text.strip()))
    await state.set_state(Reg.republic)
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text="O'zbekiston")]], resize_keyboard=True)
    await m.answer(tr(u.lang, "ask_republic"), reply_markup=kb)


@router.message(Reg.republic, F.text)
async def reg_republic(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    v = _clean(m.text, 2, 80)
    if not v:
        return await m.answer(tr(u.lang, "bad_name"))
    await state.update_data(republic=v)
    await state.set_state(Reg.region)
    await m.answer(tr(u.lang, "ask_region"), reply_markup=ReplyKeyboardRemove())


@router.message(Reg.region, F.text)
async def reg_region(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    v = _clean(m.text, 2, 80)
    if not v:
        return await m.answer(tr(u.lang, "bad_name"))
    await state.update_data(region=v)
    await state.set_state(Reg.district)
    await m.answer(tr(u.lang, "ask_district"))


@router.message(Reg.district, F.text)
async def reg_district(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    v = _clean(m.text, 2, 80)
    if not v:
        return await m.answer(tr(u.lang, "bad_name"))
    await state.update_data(district=v)
    await state.set_state(Reg.phone)
    kb = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=tr(u.lang, "btn_send_phone"), request_contact=True)]],
                             resize_keyboard=True, one_time_keyboard=True)
    await m.answer(tr(u.lang, "ask_phone"), reply_markup=kb)


async def _phone_ok(m: Message, state: FSMContext, phone: str):
    u = await get_user(m.from_user)
    digits = re.sub(r"\D", "", phone)
    if not 9 <= len(digits) <= 15:
        return await m.answer(tr(u.lang, "bad_phone"))
    await state.update_data(phone="+" + digits)
    await state.set_state(Reg.selfie)
    await m.answer(tr(u.lang, "ask_selfie"), reply_markup=ReplyKeyboardRemove())


@router.message(Reg.phone, F.contact)
async def reg_phone_contact(m: Message, state: FSMContext):
    await _phone_ok(m, state, m.contact.phone_number)


@router.message(Reg.phone, F.text)
async def reg_phone_text(m: Message, state: FSMContext):
    await _phone_ok(m, state, m.text)


# @router.message(Reg.selfie, F.photo)
# async def reg_selfie(m: Message, state: FSMContext):
#     data = await state.get_data()
#     rel = f"selfies/{m.from_user.id}_{uuid.uuid4().hex[:8]}.jpg"
#     await m.bot.download(m.photo[-1].file_id, destination=UPLOAD_DIR / rel)
#     await update_user(m.from_user.id, first_name=data["first_name"], last_name=data["last_name"], age=data["age"],
#                       republic=data["republic"], region=data["region"], district=data["district"],
#                       phone=data["phone"], selfie=rel, registered=True)
#     await state.clear()
#     u = await get_user(m.from_user)
#     await m.answer(tr(u.lang, "reg_done"), reply_markup=main_kb(u))


from .supabase_storage import supabase_enabled, upload_to_supabase

@router.message(Reg.selfie, F.photo)
async def reg_selfie(m: Message, state: FSMContext):
    data = await state.get_data()
    photo = m.photo[-1]
    buf = await m.bot.download(photo.file_id)
    if hasattr(buf, "seek"):
        buf.seek(0)
    img_bytes = buf.getvalue() if hasattr(buf, "getvalue") else buf.read()

    try:
        if supabase_enabled():
            rel = await upload_to_supabase(
                img_bytes,
                filename=f"{m.from_user.id}_{uuid.uuid4().hex[:8]}.jpg",
                content_type="image/jpeg",
            )
        else:
            rel = f"selfies/{m.from_user.id}_{uuid.uuid4().hex[:8]}.jpg"
            dest = UPLOAD_DIR / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(img_bytes)
    except Exception:
        log.exception("selfi yuklashda xato")
        u = await get_user(m.from_user)
        return await m.answer(tr(u.lang, "err"))

    await update_user(
        m.from_user.id,
        first_name=data["first_name"],
        last_name=data["last_name"],
        age=data["age"],
        republic=data["republic"],
        region=data["region"],
        district=data["district"],
        phone=data["phone"],
        selfie=rel,
        registered=True,
    )
    await state.clear()
    u = await get_user(m.from_user)
    await m.answer(tr(u.lang, "reg_done"), reply_markup=main_kb(u))




@router.message(Reg.selfie)
async def reg_selfie_bad(m: Message):
    u = await get_user(m.from_user)
    await m.answer(tr(u.lang, "bad_selfie"))


# ------------------------------------------------------------------ adminga murojaat
@router.message(Contact.text, F.text)
async def contact_send(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    await state.clear()
    text = tr(u.lang, "admin_new_msg", name=esc(full_name(u)),
              username=f"@{esc(u.username)}" if u.username else "—", chat_id=u.chat_id,
              phone=esc(u.phone or "—"), text=esc(m.text))
    async with Session() as s:
        admins = await admin_chat_ids(s)
    for cid in admins:
        async with Session() as s:
            a = await s.scalar(select(User).where(User.chat_id == cid))
        lang = a.lang if a else "uz"
        kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=tr(lang, "btn_reply"), callback_data=f"reply:{u.chat_id}")]])
        await safe(m.bot.send_message, cid, text, reply_markup=kb)
    await m.answer(tr(u.lang, "contact_sent"), reply_markup=main_kb(u))


@router.message(Contact.text)
async def contact_not_text(m: Message):
    u = await get_user(m.from_user)
    await m.answer(tr(u.lang, "contact_text_only"))


@router.callback_query(F.data.startswith("reply:"))
async def cb_reply(c: CallbackQuery, state: FSMContext):
    a = await get_user(c.from_user)
    if not a.is_admin:
        return await c.answer(tr(a.lang, "not_admin"), show_alert=True)
    target = int(c.data.split(":", 1)[1])
    async with Session() as s:
        t = await s.scalar(select(User).where(User.chat_id == target))
    await state.set_state(Reply.text)
    await state.update_data(target=target)
    await c.message.answer(tr(a.lang, "admin_reply_prompt", name=esc(full_name(t) if t else target)))
    await c.answer()


@router.message(Reply.text, F.text)
async def admin_reply_send(m: Message, state: FSMContext):
    a = await get_user(m.from_user)
    data = await state.get_data()
    await state.clear()
    async with Session() as s:
        t = await s.scalar(select(User).where(User.chat_id == data["target"]))
    lang = t.lang if t else "uz"
    res = await safe(m.bot.send_message, data["target"], tr(lang, "user_got_reply", text=esc(m.text)))
    await m.answer(tr(a.lang, "admin_reply_sent" if res else "admin_reply_fail"))



class BroadcastAd(StatesGroup):
    media = State()


def admin_kb(u: User) -> ReplyKeyboardMarkup:
    L = u.lang
    return ReplyKeyboardMarkup(resize_keyboard=True, keyboard=[
        [web_btn(tr(L, "btn_admin_open"), "/admin-app", u.chat_id)],
        [KeyboardButton(text=tr(L, "btn_ads")), KeyboardButton(text=tr(L, "btn_users_pdf"))],
        [KeyboardButton(text=tr(L, "btn_main_menu"))],
    ])


@router.message(F.text.in_(all_texts("btn_ads")))
async def btn_ads(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    if not u.is_admin:
        return await m.answer(tr(u.lang, "not_admin"))
    await state.clear()
    await state.set_state(BroadcastAd.media)
    await m.answer(tr(u.lang, "ads_prompt"), reply_markup=admin_kb(u))


@router.message(F.text.in_(all_texts("btn_users_pdf")))
async def btn_users_pdf(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    if not u.is_admin:
        return await m.answer(tr(u.lang, "not_admin"))
    await state.clear()
    wait_msg = await m.answer(tr(u.lang, "users_pdf_wait"))
    pdf_bytes, n = await build_users_pdf()
    await m.answer_document(
        BufferedInputFile(pdf_bytes, filename="foydalanuvchilar.pdf"),
        caption=tr(u.lang, "users_pdf_caption", n=n),
        reply_markup=admin_kb(u),
    )
    await safe(wait_msg.delete)


@router.message(BroadcastAd.media)
async def broadcast_ad_receive(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    if not u.is_admin:
        await state.clear()
        return await m.answer(tr(u.lang, "not_admin"))
    await state.clear()
    async with Session() as s:
        total = (await s.scalar(select(func.count()).select_from(User).where(User.registered == True))) or 0  # noqa: E712
    await m.answer(tr(u.lang, "ads_started", n=total))
    ok_cnt, fail_cnt = await broadcast_ad_message(m)
    await m.answer(tr(u.lang, "ads_done", ok=ok_cnt, fail=fail_cnt), reply_markup=admin_kb(u))



@router.message(Command("cancel"))
async def cmd_cancel(m: Message, state: FSMContext):
    u = await get_user(m.from_user)
    await state.clear()
    kb = admin_kb(u) if u.is_admin else main_kb(u)
    await m.answer(tr(u.lang, "cancelled"), reply_markup=kb)


# ------------------------------------------------------------------ boshqa xabarlar
@router.message(StateFilter(None), F.text)
async def fallback(m: Message, state: FSMContext):
    u = await need_user(m, state)
    if u:
        await m.answer(tr(u.lang, "use_menu"), reply_markup=main_kb(u))


