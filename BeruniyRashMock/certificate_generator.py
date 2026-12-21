from datetime import date
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps


def add_years(d: date, years: int) -> date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:
        # 29-fevral holati uchun 28-fevral
        return d.replace(month=2, day=28, year=d.year + years)


def _fit_font(draw: ImageDraw.ImageDraw, text: str, font_path: str, max_width: int, start_size: int, min_size: int = 14):
    size = start_size
    while size > min_size:
        font = ImageFont.truetype(font_path, size)
        bbox = draw.textbbox((0, 0), text, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font
        size -= 2
    return ImageFont.truetype(font_path, min_size)


def generate_certificate(
    template_path: str,
    user_photo_path: str | None,
    out_path: str,
    *,
    cert_number: str,
    last_name: str,
    first_name: str,
    middle_name: str,
    score: float,
    percent: float,
    grade: str,
    issued_date: date | None = None,
    director_name: str = "A.Turaqulov",
    subject: str = "Tarix",
    font_regular: str = "DejaVuSans.ttf",
    font_bold: str = "DejaVuSans-Bold.ttf",
) -> str:
    issued = issued_date or date.today()
    expires = add_years(issued, 3)

    img = Image.open(template_path).convert("RGBA")
    w, h = img.size
    draw = ImageDraw.Draw(img)

    # 1. Eski qiymatlar turgan joylarni fon rangida tozalash (agar blanka hali tozalanmagan bo'lsa)
    bg_color = (242, 229, 193, 255)
    mask_boxes = [
        (0.60, 0.285, 0.88, 0.320),  # Sertifikat raqami qiymati
        (0.39, 0.355, 0.72, 0.455),  # Familiya / Ism / Otasining ismi qiymatlari
        (0.57, 0.472, 0.88, 0.610),  # Fan, Ball, Foiz, Daraja qiymatlari
        (0.76, 0.635, 0.90, 0.672),  # Test sinovi natijasi
        (0.24, 0.768, 0.44, 0.805),  # Berilgan sana qiymati
        (0.74, 0.768, 0.93, 0.805),  # Amal qilish muddati qiymati
        (0.54, 0.865, 0.78, 0.905),  # Direktor ismi
    ]
    for x1, y1, x2, y2 in mask_boxes:
        draw.rectangle(
            (int(w * x1), int(h * y1), int(w * x2), int(h * y2)),
            fill=bg_color,
        )

    # 2. Foydalanuvchi rasmini o'ng tepa ramkaga joylash
    photo_box = (int(w * 0.742), int(h * 0.336), int(w * 0.880), int(h * 0.468))
    pw, ph = photo_box[2] - photo_box[0], photo_box[3] - photo_box[1]
    if user_photo_path and Path(user_photo_path).exists():
        avatar = Image.open(user_photo_path).convert("RGBA")
        avatar = ImageOps.fit(avatar, (pw, ph), method=Image.Resampling.LANCZOS)
        img.paste(avatar, photo_box[:2], avatar)
    else:
        draw.rectangle(photo_box, fill=(255, 255, 255, 255), outline=(180, 165, 130, 255), width=2)

    ink = (25, 25, 25, 255)
    base_size = max(16, int(h * 0.017))

    def put_text(x_ratio: float, y_ratio: float, value: str, max_w_ratio: float = 0.32, bold: bool = True):
        text = str(value).strip()
        if not text:
            return
        font_path = font_bold if bold else font_regular
        font = _fit_font(draw, text, font_path, int(w * max_w_ratio), base_size)
        draw.text((int(w * x_ratio), int(h * y_ratio)), text, fill=ink, font=font)

    # 3. Ma'lumotlarni joylashtirish
    put_text(0.61, 0.292, cert_number, max_w_ratio=0.25)
    put_text(0.39, 0.365, last_name, max_w_ratio=0.33)
    put_text(0.39, 0.396, first_name, max_w_ratio=0.33)
    put_text(0.39, 0.427, middle_name, max_w_ratio=0.33)

    put_text(0.58, 0.483, subject, max_w_ratio=0.28)
    put_text(0.58, 0.514, f"{score:g}", max_w_ratio=0.25)
    put_text(0.58, 0.545, f"{percent:g} %", max_w_ratio=0.25)
    put_text(0.58, 0.576, grade, max_w_ratio=0.25)

    put_text(0.80, 0.642, f"{score:g}", max_w_ratio=0.12)

    put_text(0.25, 0.776, issued.strftime("%d.%m.%Y"), max_w_ratio=0.18)
    put_text(0.75, 0.776, expires.strftime("%d.%m.%Y"), max_w_ratio=0.18)

    # Direktor
    put_text(0.55, 0.876, director_name, max_w_ratio=0.22)
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, "JPEG", quality=94)
    return str(out)