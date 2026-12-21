# """Sertifikat rasmini yaratish (Pillow).
#
# Admin yuklagan shablon (Sozlamalar -> Sertifikat shabloni) ustiga quyidagilar chiziladi:
#   rasm (selfi), ism-familiya, daraja, foiz, test kodi, berilgan sana, amal qilish muddati, QR kod.
# Joylashuv koordinatalari shablon o'lchamiga nisbatan (0..1) LAYOUT da berilgan -
# shablonni tayyorlaganda shu joylarni bo'sh qoldiring yoki LAYOUT ni o'zgartiring.
# Shablon yuklanmagan bo'lsa, standart chiroyli dizayn avtomatik chiziladi.
# """
# from __future__ import annotations
#
# from io import BytesIO
# from pathlib import Path
# from typing import Optional
#
# import qrcode
# from PIL import Image, ImageDraw, ImageFont, ImageOps
#
# from .config import FONT_DIR
#
# NAVY, GOLD, INK, GRAY = "#12285c", "#c9a227", "#1b2440", "#6b7390"
#
# LAYOUT = {
#     "photo": {"x": 0.075, "y": 0.33, "w": 0.17},      # chap-yuqori burchak va kenglik (balandlik = w*1.25*W)
#     "name": {"x": 0.56, "y": 0.40, "size": 0.034},
#     "level_label": {"x": 0.43, "y": 0.50},
#     "level": {"x": 0.43, "y": 0.60, "size": 0.085},
#     "percent_label": {"x": 0.69, "y": 0.50},
#     "percent": {"x": 0.69, "y": 0.60, "size": 0.05},
#     "code": {"x": 0.50, "y": 0.72, "size": 0.019},
#     "issued": {"x": 0.50, "y": 0.78, "size": 0.021},
#     "expires": {"x": 0.50, "y": 0.83, "size": 0.021},
#     "qr": {"x": 0.80, "y": 0.69, "w": 0.145},
# }
#
#
# def _font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
#     fn = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
#     for p in (FONT_DIR / fn, Path("/usr/share/fonts/truetype/dejavu") / fn,
#               Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf")):
#         try:
#             return ImageFont.truetype(str(p), size)
#         except Exception:
#             continue
#     try:
#         return ImageFont.load_default(size)
#     except Exception:
#         return ImageFont.load_default()
#
#
# def default_template(W: int = 1754, H: int = 1240) -> Image.Image:
#     img = Image.new("RGB", (W, H), "#fbf8ef")
#     d = ImageDraw.Draw(img)
#     d.rectangle([30, 30, W - 30, H - 30], outline=NAVY, width=14)
#     d.rectangle([64, 64, W - 64, H - 64], outline=GOLD, width=4)
#     d.rectangle([68, 68, W - 68, 235], fill=NAVY)
#     d.text((W / 2, 125), "BERUNIY O'QUV MARKAZI", font=_font(56), fill="#f5d76e", anchor="mm")
#     d.text((W / 2, 190), "MILLIY SERTIFIKAT  •  MOCK IMTIHON", font=_font(32, False), fill="white", anchor="mm")
#     d.text((W / 2, 305), "S E R T I F I K A T", font=_font(60), fill=NAVY, anchor="mm")
#     d.line([W * 0.35, 345, W * 0.65, 345], fill=GOLD, width=4)
#     d.text((W / 2, 392), "Ushbu sertifikat egasi quyidagi natijaga erishganini tasdiqlaydi", font=_font(26, False), fill=GRAY, anchor="mm")
#     return img
#
#
# def _center(d: ImageDraw.ImageDraw, xy, text, font, fill):
#     d.text(xy, text, font=font, fill=fill, anchor="mm")
#
#
# def render_certificate(template_path: Optional[Path], data: dict, photo_path: Optional[Path]) -> bytes:
#     """data: name, level, percent, code, number, issued, expires, qr_url"""
#     custom = False
#     img = None
#     if template_path and Path(template_path).exists():
#         try:
#             img = Image.open(template_path).convert("RGB")
#             custom = True
#         except Exception:
#             img = None
#     if img is None:
#         img = default_template()
#     W, H = img.size
#     d = ImageDraw.Draw(img)
#     L = LAYOUT
#
#     # --- rasm
#     pw = int(W * L["photo"]["w"])
#     ph = int(pw * 1.25)
#     px, py = int(W * L["photo"]["x"]), int(H * L["photo"]["y"])
#     d.rounded_rectangle([px - 8, py - 8, px + pw + 8, py + ph + 8], radius=22, fill=GOLD)
#     photo = None
#     if photo_path and Path(photo_path).exists():
#         try:
#             photo = ImageOps.fit(Image.open(photo_path).convert("RGB"), (pw, ph), Image.LANCZOS)
#         except Exception:
#             photo = None
#     if photo is None:
#         photo = Image.new("RGB", (pw, ph), "#dfe4f0")
#         ImageDraw.Draw(photo).text((pw / 2, ph / 2), "FOTO", font=_font(int(pw * 0.2)), fill=GRAY, anchor="mm")
#     mask = Image.new("L", (pw, ph), 0)
#     ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, ph], radius=16, fill=255)
#     img.paste(photo, (px, py), mask)
#
#     # --- ism familiya
#     f = _font(int(W * L["name"]["size"]))
#     name = data["name"]
#     while d.textlength(name, font=f) > W * 0.5 and f.size > 20:
#         f = _font(f.size - 2)
#     _center(d, (W * L["name"]["x"], H * L["name"]["y"]), name, f, NAVY)
#     d.line([W * 0.33, H * L["name"]["y"] + f.size * 0.8, W * 0.79, H * L["name"]["y"] + f.size * 0.8], fill=GOLD, width=3)
#
#     # --- daraja va foiz
#     lf = _font(int(W * 0.015), False)
#     _center(d, (W * L["level_label"]["x"], H * L["level_label"]["y"]), "DARAJA", lf, GRAY)
#     _center(d, (W * L["level"]["x"], H * L["level"]["y"]), data["level"], _font(int(W * L["level"]["size"])), GOLD if not custom else NAVY)
#     _center(d, (W * L["percent_label"]["x"], H * L["percent_label"]["y"]), "NATIJA", lf, GRAY)
#     _center(d, (W * L["percent"]["x"], H * L["percent"]["y"]), data["percent"], _font(int(W * L["percent"]["size"])), NAVY)
#
#     # --- ma'lumotlar
#     _center(d, (W * L["code"]["x"], H * L["code"]["y"]), f"Test kodi: {data['code']}   •   № {data['number']}", _font(int(W * L["code"]["size"]), False), GRAY)
#     _center(d, (W * L["issued"]["x"], H * L["issued"]["y"]), f"Berilgan sana: {data['issued']}", _font(int(W * L["issued"]["size"])), INK)
#     _center(d, (W * L["expires"]["x"], H * L["expires"]["y"]), f"Amal qilish muddati: {data['expires']}", _font(int(W * L["expires"]["size"])), INK)
#
#     # --- QR (bot ochiladi)
#     qw = int(W * L["qr"]["w"])
#     qx, qy = int(W * L["qr"]["x"]), int(H * L["qr"]["y"])
#     qr = qrcode.QRCode(box_size=8, border=1)
#     qr.add_data(data["qr_url"])
#     qr.make(fit=True)
#     qimg = qr.make_image(fill_color=NAVY, back_color="white").convert("RGB").resize((qw, qw), Image.NEAREST)
#     d.rectangle([qx - 8, qy - 8, qx + qw + 8, qy + qw + 8], fill="white", outline=GOLD, width=3)
#     img.paste(qimg, (qx, qy))
#     _center(d, (qx + qw / 2, qy + qw + 30), "Botni ochish uchun skanerlang", _font(int(W * 0.011), False), GRAY)
#
#     buf = BytesIO()
#     img.save(buf, "PNG", optimize=True)
#     return buf.getvalue()

from __future__ import annotations

import math
import os
from datetime import date
from io import BytesIO
from pathlib import Path
from typing import Any, Optional

import numpy as np
import qrcode
from PIL import Image, ImageChops, ImageDraw, ImageFont

from .config import BOT_USERNAME

# ==================== O‘LCHAMLAR VA RANGLAR ====================
W, H = 1240, 1754  # A4 formati (150 DPI)

DARK = (28, 22, 14)
TEXT = (38, 30, 20)
GRAY = (95, 82, 62)
GOLD = (184, 155, 94)
GOLD_DARK = (139, 106, 30)
LINE = (201, 178, 126)

REG_FONTS = [
    "NotoSerif-Regular.ttf",
    "times.ttf",
    "georgia.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "C:\\Windows\\Fonts\\times.ttf",
]
BOLD_FONTS = [
    "NotoSerif-Bold.ttf",
    "timesbd.ttf",
    "georgiab.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "C:\\Windows\\Fonts\\timesbd.ttf",
]


def get_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
    candidates = BOLD_FONTS if bold else REG_FONTS
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


# ==================== GRAFIK ELEMENTLAR ====================
def _make_background() -> Image.Image:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = W * 0.5, H * 0.52
    d = np.sqrt(((xx - cx) / (W * 0.62)) ** 2 + ((yy - cy) / (H * 0.55)) ** 2)
    d = np.clip(d, 0, 1)[..., None]
    center = np.array([253, 247, 230], np.float32)
    edge = np.array([233, 208, 150], np.float32)
    arr = (center * (1 - d) + edge * d).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def _add_lattice(img: Image.Image) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    step = 28
    col = (190, 160, 100, 38)
    for x in range(-H, W + H, step):
        d.line([(x, 0), (x + H, H)], fill=col, width=1)
        d.line([(x, 0), (x - H, H)], fill=col, width=1)
    return Image.alpha_composite(img, layer)


def _draw_hexagram(d: ImageDraw.ImageDraw, center: tuple[int, int], r: float, color, width: int) -> None:
    cx, cy = center
    up = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in (90, 210, 330)]
    dn = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in (270, 30, 150)]
    d.line(up + [up[0]], fill=color, width=width, joint="curve")
    d.line(dn + [dn[0]], fill=color, width=width, joint="curve")


def _add_star_patterns(img: Image.Image) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    col = (255, 248, 226, 235)
    for c, r in [
        ((1010, 120), 112), ((1150, 120), 112), ((1080, 240), 112),
        ((1220, 240), 112), ((1080, 0), 112), ((1220, 0), 112),
    ]:
        _draw_hexagram(d, c, r, col, 9)
    for c, r in [
        ((100, 1640), 112), ((240, 1640), 112), ((170, 1520), 112),
        ((30, 1520), 112), ((170, 1760), 112), ((30, 1760), 112),
    ]:
        _draw_hexagram(d, c, r, col, 9)

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rectangle([40, 40, W - 40, H - 40], fill=255)
    alpha = (np.array(layer.split()[3], np.float32) * (np.array(mask, np.float32) / 255)).astype(np.uint8)
    layer.putalpha(Image.fromarray(alpha))
    return Image.alpha_composite(img, layer)


def _draw_borders(img: Image.Image) -> None:
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=(255, 252, 240), width=6)
    d.rectangle([36, 36, W - 37, H - 37], outline=GOLD, width=2)


def _draw_spaced_text(d: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, f, fill, spacing: int = 0) -> None:
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + spacing * max(0, len(text) - 1)
    x = xy[0] - total / 2
    y = xy[1]
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill, anchor="lm")
        x += w + spacing


def _insert_logo(img: Image.Image, logo_path: Optional[Path]) -> None:
    d = ImageDraw.Draw(img)
    cx, cy = 620, 167
    size = 190

    d.ellipse([cx - 106, cy - 106, cx + 106, cy + 106], fill=(255, 252, 242), outline=GOLD, width=3)
    d.ellipse([cx - 99, cy - 99, cx + 99, cy + 99], outline=(214, 190, 130), width=2)
    d.ellipse([cx - size // 2, cy - size // 2, cx + size // 2, cy + size // 2], fill=(5, 17, 40))

    if logo_path and logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA")
        w, h = logo.size
        s = min(w, h)
        logo = logo.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((size, size), Image.LANCZOS)

        ss = 4
        mask = Image.new("L", (size * ss, size * ss), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, size * ss - 1, size * ss - 1], fill=255)
        mask = mask.resize((size, size), Image.LANCZOS)
        logo.putalpha(ImageChops.multiply(logo.split()[3], mask))
        img.alpha_composite(logo, (cx - size // 2, cy - size // 2))
    else:
        gold = (214, 168, 80)
        d.line([(cx, 100), (cx - 52, 188), (cx + 52, 188), (cx, 100)], fill=gold, width=5, joint="curve")
        d.text((cx, 204), "BERUNIY", font=get_font(21, True), fill=gold, anchor="mm")
        _draw_spaced_text(d, (cx, 219), "MOCK", get_font(9), gold, spacing=3)


def _draw_badge(img: Image.Image, daraja: str) -> None:
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([955, 618, 1125, 788], radius=10, fill=(252, 245, 225), outline=GOLD, width=2)
    cx, cy, r = 1040, 703, 70
    n = 90
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=GOLD)

    f_size = 52 if len(daraja) <= 2 else 40
    d.text((cx, cy - 4), str(daraja), font=get_font(f_size, True), fill=GOLD_DARK, anchor="mm")
    d.text((cx, cy + 44), "daraja", font=get_font(18), fill=GRAY, anchor="mm")


def _insert_qr_code(img: Image.Image, bot_username: str, cert_no: str, qr_url: str | None = None) -> None:
    clean_bot = (bot_username or BOT_USERNAME or "").replace("@", "").strip()
    url = qr_url or (f"https://t.me/{clean_bot}?start={cert_no.replace('-', '_')}" if clean_bot else "")
    if not url:
        return

    d = ImageDraw.Draw(img)
    d.rectangle([533, 1508, 707, 1682], fill="white")

    qr = qrcode.QRCode(border=0, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(url)
    qr.make(fit=True)
    q_img = qr.make_image(fill_color=(10, 10, 10), back_color="white").convert("RGB").resize((140, 140), Image.NEAREST)
    img.paste(q_img, (550, 1525))


def generate_certificate_image(
    data: dict[str, Any],
    logo_path: Optional[Path] = None,
    photo_path: Optional[Path] = None,
) -> bytes:
    img = _make_background()
    img = _add_lattice(img)
    img = _add_star_patterns(img)
    _draw_borders(img)

    # Logotip (bo'lmasa foydalanuvchi rasmi, u ham bo'lmasa zaxira logotip)
    _insert_logo(img, logo_path or photo_path)

    d = ImageDraw.Draw(img)

    markaz = str(data.get("markaz_nomi") or "BERUNIY RASH MOCK")
    sub_title = str(data.get("sub_title") or "Tarix fanidan milliy sertifikat formatidagi mock testlar")
    cert_no = str(data.get("number") or data.get("cert_no") or "")
    full_name_str = str(data.get("name") or "").strip()
    familiya = str(data.get("familiya") or (full_name_str.split()[0] if full_name_str else "")).upper()
    ism = str(data.get("ism") or (" ".join(full_name_str.split()[1:]) if len(full_name_str.split()) > 1 else "")).upper()
    otasi = str(data.get("otasi") or "—").upper()
    fan = str(data.get("subject") or data.get("fan") or "Tarix")
    ball = str(data.get("score") or data.get("ball") or "—")
    foiz = str(data.get("percent") or data.get("foiz") or "—")
    daraja = str(data.get("level") or data.get("daraja") or "")
    sana = str(data.get("issued") or data.get("sana") or date.today().strftime("%d.%m.%Y"))
    bot_handle = str(data.get("bot") or (f"@{BOT_USERNAME}" if BOT_USERNAME else "@bot"))
    kanal = str(data.get("kanal") or "t.me/BeruniyRashMock")

    # 1. Sarlavha
    _draw_spaced_text(d, (620, 306), markaz, get_font(36, True), DARK, spacing=3)
    d.text((620, 350), sub_title, font=get_font(22), fill=(70, 58, 40), anchor="mm")
    d.line([(110, 387), (1130, 387)], fill=(20, 16, 10), width=4)

    d.text((620, 440), "MOCK TEST NATIJASI", font=get_font(33, True), fill=DARK, anchor="mm")
    d.text((620, 487), "TO‘G‘RISIDA SERTIFIKAT", font=get_font(33, True), fill=DARK, anchor="mm")

    # 2. Raqam
    d.text((115, 560), "Sertifikat raqami:", font=get_font(24), fill=TEXT, anchor="lm")
    d.text((640, 559), cert_no, font=get_font(25, True), fill=DARK, anchor="lm")
    d.line([(110, 598), (1130, 598)], fill=LINE, width=2)

    # 3. Talaba
    for lab, val, y in [
        ("Familiyasi:", familiya, 649),
        ("Ismi:", ism, 699),
        ("Otasining ismi:", otasi, 749),
    ]:
        d.text((115, y), lab, font=get_font(24), fill=TEXT, anchor="lm")
        d.text((470, y), val, font=get_font(25, True), fill=DARK, anchor="lm")

    _draw_badge(img, daraja)
    d.line([(110, 818), (1130, 818)], fill=LINE, width=2)

    # 4. Umumiy natijalar
    foiz_txt = foiz if "%" in foiz else f"{foiz} %"
    for lab, val, y, fs in [
        ("Fan:", fan, 868, 30),
        ("Umumiy to‘plagan bali (Rasch):", ball, 922, 29),
        ("Foiz ko‘rsatkichi:", foiz_txt, 976, 29),
        ("Sertifikat darajasi:", daraja, 1030, 29),
    ]:
        d.text((115, y), lab, font=get_font(28), fill=TEXT, anchor="lm")
        d.text((640, y), val, font=get_font(fs, True), fill=DARK, anchor="lm")

    # 5. Bo‘limlar
    bolimlar = list(data.get("bolimlar") or [])
    if bolimlar:
        d.text((112, 1126), "Bo‘limlar bo‘yicha test natijalari:", font=get_font(25, True), fill=DARK, anchor="lm")
        y = 1170
        for name, pct in bolimlar[:6]:
            d.text((121, y), str(name), font=get_font(23), fill=TEXT, anchor="lm")
            pct_str = str(pct) if "%" in str(pct) else f"{pct} %"
            d.text((1124, y), pct_str, font=get_font(23), fill=TEXT, anchor="rm")
            y += 42

    # 6. Sana
    d.line([(110, 1440), (1130, 1440)], fill=LINE, width=2)
    d.text((115, 1472), "Berilgan sanasi:", font=get_font(23), fill=TEXT, anchor="lm")
    d.text((315, 1471), sana, font=get_font(25, True), fill=DARK, anchor="lm")

    # 7. QR va kontaktlar
    _insert_qr_code(img, bot_handle, cert_no, data.get("qr_url"))
    d.text((505, 1580), "Telegram bot", font=get_font(20), fill=GRAY, anchor="rm")
    d.text((505, 1614), bot_handle, font=get_font(27, True), fill=DARK, anchor="rm")

    d.text((736, 1580), "Telegram kanal", font=get_font(20), fill=GRAY, anchor="lm")
    d.text((736, 1614), kanal, font=get_font(27, True), fill=DARK, anchor="lm")

    d.text(
        (620, 1697),
        f"{markaz} mock testi natijasi · rasmiy davlat sertifikati emas",
        font=get_font(16),
        fill=GRAY,
        anchor="mm",
    )

    buf = BytesIO()
    img.convert("RGB").save(buf, format="PNG", quality=95, dpi=(150, 150))
    return buf.getvalue()


def render_certificate(
    template_path: Optional[Path],
    data: dict[str, Any],
    photo_path: Optional[Path] = None,
) -> bytes:
    """`app/api.py` dagi `make_cert` bilan mos interfeys."""
    logo = Path(template_path) if template_path and Path(template_path).exists() else None
    return generate_certificate_image(data=data, logo_path=logo, photo_path=photo_path)
