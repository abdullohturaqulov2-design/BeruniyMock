from pathlib import Path
from aiogram import Bot
from aiogram.types import FSInputFile
from certificate_generator import generate_certificate


async def send_certificate_to_user(bot: Bot, user: dict, result: dict) -> None:
    out_file = Path("/tmp") / f"cert_{user['telegram_id']}_{result['id']}.jpg"

    generate_certificate(
        template_path=str(Path(file).resolve().parent / "assets" / "cert_template.jpg"),
        user_photo_path=user.get("photo_path"),
        out_path=str(out_file),
        cert_number=result["cert_number"],
        last_name=user["last_name"],
        first_name=user["first_name"],
        middle_name=user["middle_name"],
        score=float(result["score"]),
        percent=float(result["percent"]),
        grade=result["grade"],
        issued_date=result["issued_date"],  # date obyekti
        director_name="A.Turaqulov",
        subject="Tarix",
    )

    try:
        await bot.send_document(
            chat_id=user["telegram_id"],
            document=FSInputFile(str(out_file)),
            caption=f"Tarix fani sertifikati ({result['grade']} • {result['percent']:g}%)",
        )
    finally:
        out_file.unlink(missing_ok=True)