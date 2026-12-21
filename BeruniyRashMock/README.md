# 🎓 BeruniyRashMock — Telegram bot + Mini App (Python)

Milliy sertifikat mock testlarini o'tkazish uchun to'liq tizim:
**aiogram 3** (bot) + **FastAPI** (Mini App API) + **SQLAlchemy** (SQLite / PostgreSQL) + **Rasch** baholash + **Pillow** (sertifikat) + **reportlab** (PDF hisobot).
Backend to'liq Python'da. Mini App — oddiy HTML/CSS/JS (build kerak emas).

## 🚀 Ishga tushirish

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # va to'ldiring
python main.py
```

`.env` da albatta to'ldiring:

| O'zgaruvchi | Izoh |
|---|---|
| `BOT_TOKEN` | @BotFather dan token |
| `BOT_USERNAME` | Bot username (QR kod shu botni ochadi) |
| `WEBAPP_URL` | Mini App uchun **HTTPS** manzil. Lokal sinov: `ngrok http 8080` yoki `cloudflared tunnel --url http://localhost:8080` |
| `ADMIN_IDS` | Birinchi adminlar chat ID lari (vergul bilan). ID ni @userinfobot dan bilib oling |
| `DATABASE_URL` | Bo'sh = SQLite (`data/app.db`). PostgreSQL: `postgresql://user:pass@host/db` |
| `CENTER_LAT/LON/NAME/ADDRESS` | «Manzilni ko'rish» tugmasi yuboradigan lokatsiya |

Server (`PORT`, default 8080) ichida bot (polling), API, Mini App sahifalari va avtomatik test yakunlash (watcher) birga ishlaydi.

## 👤 Foydalanuvchi oqimi
1. `/start` → username va chat ID avtomatik olinadi → til → ism, familiya, yosh, respublika, viloyat, tuman, telefon, **selfi**.
2. Reply tugmalar: **🌐 Til tanlash**, **📍 Manzilni ko'rish**, **📞 Adminga murojaat**, **👤 Profilni ochish** (Mini App). Buyruq menyusida `/start`.
3. **Adminga murojaat** → xabar adminlarga ism, username, chat ID, telefon bilan boradi, tagida **↩️ Javob berish** tugmasi; admin yozgan javob foydalanuvchiga yetkaziladi.
4. **Mini App**: Dashboard (yangiliklar: matn/rasm/video, kun motivatsiyasi, faol testlar), Milliy sertifikat (kod → titul), Natijalarim, Sertifikatlarim, Profil (tahrirlash, selfi almashtirish, til, tungi/kunduzgi rejim).
   Telegramda username o'zgarsa, profil ochilganda chat ID orqali avtomatik yangilanadi.

### Titul qoidalari
- 1–32: A B C D · 33–35: A B C D E F · 36–45: yopiq savol, har birida `a)` va `b)` (maks 30 belgi).
- Bitta javob belgilangach **o'zgartirib bo'lmaydi** (serverda ham tekshiriladi).
- Belgilangan / belgilanmagan soni doim ko'rinib turadi. «Testni yakunlash» → natija test tugagach «Natijalarim» da chiqadi.

## 🛠 Admin
- `/admin` (faqat adminlarga ko'rinadi) → **🛠 Admin panelni ochish** va **🏠 Asosiy menyu** tugmalari.
- Mini App bo'limlari: **Dashboard** (statistika, yangilik joylash), **Testlar** (yangi test: titul + kod + ixtiyoriy PDF; faol testlarni yakunlash; PDF keyinroq ham yuklash), **Foydalanuvchilar** (umumiy o'rin, test bo'yicha o'rinlar, to'liq ma'lumot), **Sozlamalar** (admin qo'shish/o'chirish, til, test davomiyligi, sertifikat shabloni), **Natijalar** (yakunlangan testlar, reyting, PDF hisobot).
- Test boshlanganda barcha foydalanuvchilarga kod + «Testni boshlash» tugmasi (+ PDF) yuboriladi. PDF keyin yuklansa ham (hatto test tugagan bo'lsa ham) test kodi bilan yuboriladi.
- Test **90 daqiqada** (sozlamalardan o'zgartiriladi) avtomatik yakunlanadi, foydalanuvchilarga natija xabari, adminlarga **PDF hisobot** (ishtirokchilar, o'rtacha, darajalar, reyting) yuboriladi.

## 📐 RASH (Rasch) baholash — `app/rash.py`
- Ball: 1–32 → 1.1; 33–35 → 2.1; 36–45 → 3.1 (a 1.55 + b 1.55). Maks 72.5.
- Ishtirokchilar ≥ 5 bo'lsa item qiyinliklari guruh javoblaridan JMLE bilan kalibrlanadi (apriori bilan aralashtirilib), qobiliyat (θ) og'irlikli Rasch tenglamasidan topiladi; foiz = standart test xarakteristik egri chizig'i.
- Darajalar: **A+ ≥70, A ≥65, B+ ≥60, B ≥55, C+ ≥50, C ≥46**. C dan past bo'lsa sertifikat **berilmaydi**; kuniga qarab o'zgaradigan motivatsiya xabari beriladi.
- Chegaralarni `LEVELS` ro'yxatida o'zgartiring.

## 🎓 Sertifikat — `app/certificate.py`
- Admin → Sozlamalar → shablon rasmini (tavsiya 1754×1240) yuklaydi. Ustiga: selfi, ism-familiya, daraja, foiz, test kodi, berilgan sana, **+3 yil** amal qilish muddati va **QR kod** (skaner qilinsa `https://t.me/BOT_USERNAME` ochiladi) chiziladi.
- Joylashuv `LAYOUT` lug'atida (shablon o'lchamiga nisbatan 0..1). Shablon yuklanmasa standart chiroyli dizayn ishlatiladi.
- Sertifikat faqat tegishli natija bo'lgandagina «Sertifikatlarim» da chiqadi va «Natijalarim» dagi test ichida «Sertifikatni ko'rish» tugmasi paydo bo'ladi.

## 🗂 Tuzilma
```
main.py               # bot + server + watcher
app/bot_handlers.py   # ro'yxatdan o'tish, menyu, murojaat, /admin
app/services.py       # test yakunlash, xabar tarqatish, hisobotlar
app/rash.py           # Rasch baholash, darajalar, motivatsiya
app/certificate.py    # sertifikat rasmi
app/reports.py        # PDF hisobot
app/api.py, admin_api.py, deps.py, web.py   # FastAPI
app/db.py, config.py, security.py, texts.py
webapp/user, webapp/admin, webapp/static    # Mini App (HTML/CSS/JS)
```

## 🔒 Xavfsizlik
Mini App so'rovlari Telegram `initData` (HMAC) yoki bot beradigan imzolangan token orqali tasdiqlanadi (reply-keyboard Mini App'larida initData bo'lmaydi). Admin API faqat `is_admin` foydalanuvchilarga ochiq.
