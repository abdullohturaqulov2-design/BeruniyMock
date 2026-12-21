"""Sertifikat rasmini yaratish (Pillow).

Admin yuklagan shablon (Sozlamalar -> Sertifikat shabloni) ustiga quyidagilar chiziladi:
  rasm (selfi), ism-familiya, daraja, foiz, test kodi, berilgan sana, amal qilish muddati, QR kod.
Joylashuv koordinatalari shablon o'lchamiga nisbatan (0..1) LAYOUT da berilgan -
shablonni tayyorlaganda shu joylarni bo'sh qoldiring yoki LAYOUT ni o'zgartiring.
Shablon yuklanmagan bo'lsa, standart chiroyli dizayn avtomatik chiziladi.
"""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from typing import Optional

import qrcode
from PIL import Image, ImageDraw, ImageFont, ImageOps

from .config import FONT_DIR

NAVY, GOLD, INK, GRAY = "#12285c", "#c9a227", "#1b2440", "#6b7390"

LAYOUT = {
    "photo": {"x": 0.075, "y": 0.33, "w": 0.17},      # chap-yuqori burchak va kenglik (balandlik = w*1.25*W)
    "name": {"x": 0.56, "y": 0.40, "size": 0.034},
    "level_label": {"x": 0.43, "y": 0.50},
    "level": {"x": 0.43, "y": 0.60, "size": 0.085},
    "percent_label": {"x": 0.69, "y": 0.50},
    "percent": {"x": 0.69, "y": 0.60, "size": 0.05},
    "code": {"x": 0.50, "y": 0.72, "size": 0.019},
    "issued": {"x": 0.50, "y": 0.78, "size": 0.021},
    "expires": {"x": 0.50, "y": 0.83, "size": 0.021},
    "qr": {"x": 0.80, "y": 0.69, "w": 0.145},
}


def _font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont:
    fn = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for p in (FONT_DIR / fn, Path("/usr/share/fonts/truetype/dejavu") / fn,
              Path("C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf")):
        try:
            return ImageFont.truetype(str(p), size)
        except Exception:
            continue
    try:
        return ImageFont.load_default(size)
    except Exception:
        return ImageFont.load_default()


def default_template(W: int = 1754, H: int = 1240) -> Image.Image:
    img = Image.new("RGB", (W, H), "#fbf8ef")
    d = ImageDraw.Draw(img)
    d.rectangle([30, 30, W - 30, H - 30], outline=NAVY, width=14)
    d.rectangle([64, 64, W - 64, H - 64], outline=GOLD, width=4)
    d.rectangle([68, 68, W - 68, 235], fill=NAVY)
    d.text((W / 2, 125), "BERUNIY O'QUV MARKAZI", font=_font(56), fill="#f5d76e", anchor="mm")
    d.text((W / 2, 190), "MILLIY SERTIFIKAT  •  MOCK IMTIHON", font=_font(32, False), fill="white", anchor="mm")
    d.text((W / 2, 305), "S E R T I F I K A T", font=_font(60), fill=NAVY, anchor="mm")
    d.line([W * 0.35, 345, W * 0.65, 345], fill=GOLD, width=4)
    d.text((W / 2, 392), "Ushbu sertifikat egasi quyidagi natijaga erishganini tasdiqlaydi", font=_font(26, False), fill=GRAY, anchor="mm")
    return img


def _center(d: ImageDraw.ImageDraw, xy, text, font, fill):
    d.text(xy, text, font=font, fill=fill, anchor="mm")


def render_certificate(template_path: Optional[Path], data: dict, photo_path: Optional[Path]) -> bytes:
    """data: name, level, percent, code, number, issued, expires, qr_url"""
    custom = False
    img = None
    if template_path and Path(template_path).exists():
        try:
            img = Image.open(template_path).convert("RGB")
            custom = True
        except Exception:
            img = None
    if img is None:
        img = default_template()
    W, H = img.size
    d = ImageDraw.Draw(img)
    L = LAYOUT

    # --- rasm
    pw = int(W * L["photo"]["w"])
    ph = int(pw * 1.25)
    px, py = int(W * L["photo"]["x"]), int(H * L["photo"]["y"])
    d.rounded_rectangle([px - 8, py - 8, px + pw + 8, py + ph + 8], radius=22, fill=GOLD)
    photo = None
    if photo_path and Path(photo_path).exists():
        try:
            photo = ImageOps.fit(Image.open(photo_path).convert("RGB"), (pw, ph), Image.LANCZOS)
        except Exception:
            photo = None
    if photo is None:
        photo = Image.new("RGB", (pw, ph), "#dfe4f0")
        ImageDraw.Draw(photo).text((pw / 2, ph / 2), "FOTO", font=_font(int(pw * 0.2)), fill=GRAY, anchor="mm")
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, ph], radius=16, fill=255)
    img.paste(photo, (px, py), mask)

    # --- ism familiya
    f = _font(int(W * L["name"]["size"]))
    name = data["name"]
    while d.textlength(name, font=f) > W * 0.5 and f.size > 20:
        f = _font(f.size - 2)
    _center(d, (W * L["name"]["x"], H * L["name"]["y"]), name, f, NAVY)
    d.line([W * 0.33, H * L["name"]["y"] + f.size * 0.8, W * 0.79, H * L["name"]["y"] + f.size * 0.8], fill=GOLD, width=3)

    # --- daraja va foiz
    lf = _font(int(W * 0.015), False)
    _center(d, (W * L["level_label"]["x"], H * L["level_label"]["y"]), "DARAJA", lf, GRAY)
    _center(d, (W * L["level"]["x"], H * L["level"]["y"]), data["level"], _font(int(W * L["level"]["size"])), GOLD if not custom else NAVY)
    _center(d, (W * L["percent_label"]["x"], H * L["percent_label"]["y"]), "NATIJA", lf, GRAY)
    _center(d, (W * L["percent"]["x"], H * L["percent"]["y"]), data["percent"], _font(int(W * L["percent"]["size"])), NAVY)

    # --- ma'lumotlar
    _center(d, (W * L["code"]["x"], H * L["code"]["y"]), f"Test kodi: {data['code']}   •   № {data['number']}", _font(int(W * L["code"]["size"]), False), GRAY)
    _center(d, (W * L["issued"]["x"], H * L["issued"]["y"]), f"Berilgan sana: {data['issued']}", _font(int(W * L["issued"]["size"])), INK)
    _center(d, (W * L["expires"]["x"], H * L["expires"]["y"]), f"Amal qilish muddati: {data['expires']}", _font(int(W * L["expires"]["size"])), INK)

    # --- QR (bot ochiladi)
    qw = int(W * L["qr"]["w"])
    qx, qy = int(W * L["qr"]["x"]), int(H * L["qr"]["y"])
    qr = qrcode.QRCode(box_size=8, border=1)
    qr.add_data(data["qr_url"])
    qr.make(fit=True)
    qimg = qr.make_image(fill_color=NAVY, back_color="white").convert("RGB").resize((qw, qw), Image.NEAREST)
    d.rectangle([qx - 8, qy - 8, qx + qw + 8, qy + qw + 8], fill="white", outline=GOLD, width=3)
    img.paste(qimg, (qx, qy))
    _center(d, (qx + qw / 2, qy + qw + 30), "Botni ochish uchun skanerlang", _font(int(W * 0.011), False), GRAY)

    buf = BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()
