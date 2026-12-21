import { db } from "@/db";
import { sql } from "drizzle-orm";

export const dynamic = "force-dynamic";

const features = [
  ["🤖", "Telegram bot (aiogram 3)", "Ro'yxatdan o'tish, selfi, 3 til, manzil, adminga murojaat va javob berish."],
  ["📱", "Foydalanuvchi Mini App", "Dashboard, Milliy sertifikat titul, Natijalarim, Sertifikatlarim, Profil, tungi/kunduzgi rejim."],
  ["🛠", "Admin Mini App", "Dashboard + yangiliklar, testlar, foydalanuvchilar reytingi, natijalar, sozlamalar."],
  ["📐", "RASH (Rasch) baholash", "A+ dan C gacha daraja, C dan past bo'lsa sertifikat yo'q, har kuni yangi motivatsiya."],
  ["🎓", "Sertifikat + QR", "Admin shabloni ustiga selfi, ism, daraja, foiz, 3 yillik muddat va bot QR kodi."],
  ["📄", "PDF hisobot", "Test yakunlanganda adminga ishtirokchilar, o'rtacha va reyting PDF sifatida yuboriladi."],
];

export default async function HomePage() {
  await db.execute(sql`select 1`);

  return (
    <main className="min-h-screen bg-gradient-to-br from-indigo-700 via-indigo-600 to-cyan-500 px-6 py-14">
      <section className="mx-auto w-full max-w-3xl rounded-3xl bg-white p-8 shadow-2xl sm:p-12">
        <p className="m-0 text-sm font-semibold uppercase tracking-widest text-indigo-600">Python · aiogram · FastAPI</p>
        <h1 className="mt-3 text-4xl font-extrabold leading-tight text-slate-900 sm:text-5xl">BeruniyRashMock</h1>
        <p className="mt-4 text-lg text-slate-600">
          Milliy sertifikat mock testlari uchun Telegram bot, foydalanuvchi va admin Mini App. Backend to&apos;liq
          Python tilida yozilgan — to&apos;liq kod ZIP faylda.
        </p>

        <a
          href="/BeruniyRashMock.zip"
          download
          className="mt-8 inline-flex items-center gap-3 rounded-2xl bg-indigo-600 px-7 py-4 text-lg font-bold text-white shadow-lg transition hover:bg-indigo-700"
        >
          ⬇️ BeruniyRashMock.zip yuklab olish
        </a>

        <div className="mt-10 grid gap-4 sm:grid-cols-2">
          {features.map(([icon, title, text]) => (
            <div key={title} className="rounded-2xl border border-slate-200 bg-slate-50 p-5">
              <div className="text-3xl">{icon}</div>
              <h3 className="mt-2 text-base font-bold text-slate-900">{title}</h3>
              <p className="mt-1 text-sm text-slate-600">{text}</p>
            </div>
          ))}
        </div>

        <div className="mt-10 rounded-2xl bg-slate-900 p-6 text-sm text-slate-100">
          <p className="mb-3 font-bold text-cyan-300">Ishga tushirish</p>
          <pre className="overflow-x-auto whitespace-pre-wrap leading-relaxed">{`unzip BeruniyRashMock.zip && cd BeruniyRashMock
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # BOT_TOKEN, WEBAPP_URL (https), ADMIN_IDS
python main.py`}</pre>
          <p className="mt-3 text-slate-400">Batafsil: ZIP ichidagi README.md</p>
        </div>
      </section>
    </main>
  );
}
