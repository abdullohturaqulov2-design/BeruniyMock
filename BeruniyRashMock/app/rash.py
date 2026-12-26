"""Rasch (RASH) modeli asosida baholash.

Test tuzilishi (45 ta savol, 55 ta "item"):
  1-32   : A-D variantli, 1 ta item, og'irligi 1.1
  33-35  : A-F variantli, 1 ta item, og'irligi 2.1
  36-45  : yopiq savol, har birida a) va b) qismlar = 2 ta item, har biri 1.55 (jami 3.1)
Maksimal ball: 32*1.1 + 3*2.1 + 10*3.1 = 72.5

Baholash bosqichlari:
 1. Har bir item 0/1 sifatida tekshiriladi.
 2. Ishtirokchilar soni >= 5 bo'lsa, item qiyinliklari (b) JMLE usulida guruh javoblaridan
    kalibrlanadi va apriori qiyinliklar bilan aralashtiriladi (shrinkage). Kam bo'lsa apriori b ishlatiladi.
 3. Har bir ishtirokchining qobiliyati (theta) og'irlikli Rasch tenglamasi
        sum(w_i * x_i) = sum(w_i * P_i(theta))
    ni Nyuton usulida yechish orqali topiladi (qiyin itemlar ko'proq hissa qo'shadi).
 4. Foiz = 100 * sum(w_i * P_i(theta; b_ref)) / sum(w_i)   (b_ref - standart qiyinliklar).
 5. Daraja foizga qarab beriladi, C dan past bo'lsa sertifikat berilmaydi.
"""
from __future__ import annotations

from datetime import date
from typing import Optional

import numpy as np


import json
import logging
import re
import urllib.request



# (daraja, minimal foiz) - past darajaga sertifikat berilmaydi
# LEVELS = [("A+", 70.0), ("A", 65.0), ("B+", 60.0), ("B", 55.0), ("C+", 50.0), ("C", 46.0)]
# (daraja, minimal ball) - maksimal ball 72.5; past darajaga sertifikat berilmaydi
LEVELS = [
    ("A+", 70.0),
    ("A", 65.0),
    ("B+", 60.0),
    ("B", 55.0),
    ("C+", 50.0),
    ("C", 46.0),
]
CERT_LEVELS = {l for l, _ in LEVELS}
MIN_CALIBRATION = 5
SHRINK_K = 10.0


# def level_for(percent: float) -> str:
#     for name, lo in LEVELS:
#         if percent >= lo:
#             return name
#     return ""

def level_for(score: float) -> str:
    for name, lo in LEVELS:
        if score >= lo:
            return name
    return ""


def _build_items():
    items = []  # (q, part, weight, prior_b)
    for q in range(1, 33):
        items.append((q, None, 1.1, -0.4))
    for q in range(33, 36):
        items.append((q, None, 2.1, 0.6))
    for q in range(36, 46):
        items.append((q, "a", 1.55, 1.0))
        items.append((q, "b", 1.55, 1.0))
    return items



TARGET_MAX_SCORE = 100.0  # Hammasini topsa 100.0 ball
BASE_PERCENT_SCORE = 65.0  # Foiz hisoblash bazasi (xohlasangiz 100.0 qiling)

ITEMS = _build_items()
_raw_w = np.array([i[2] for i in ITEMS], dtype=float)
_scale = TARGET_MAX_SCORE / float(_raw_w.sum())

W = _raw_w * _scale
B0 = np.array([i[3] for i in ITEMS], dtype=float)
MAX_SCORE = float(W.sum())  # 100.0


def percent_for_score(raw: float) -> float:
    if raw <= 0:
        return 0.0
    return round(min(100.0, max(0.0, 100.0 * float(raw) / BASE_PERCENT_SCORE)), 1)


def level_for(score: float, correct_count: int = 0, total_questions: int = 45) -> str:
    """Ball bo'yicha daraja; agar foydalanuvchi juda ko'p savolni (masalan >= 34/45) topgan bo'lsa,
    past daraja (C) ga tushib qolmasligi uchun yordamchi tayanch qo'llaydi."""
    for name, lo in LEVELS:
        if score >= lo:
            return name
    # Yechilgan savollar sonini ham hisobga olish (masalan, kechagi 34/45 holati)
    if total_questions > 0 and correct_count >= 34 and score >= 40.0:
        return "C"
    return ""



# ITEMS = _build_items()
# W = np.array([i[2] for i in ITEMS])
# B0 = np.array([i[3] for i in ITEMS])
# MAX_SCORE = float(W.sum())


# ---------------------------------------------------------------- javoblarni tekshirish
def _norm(s: str) -> str:
    s = str(s).strip().lower()
    for ch in ("ʻ", "ʼ", "’", "‘", "`", "´"):
        s = s.replace(ch, "'")
    return re.sub(r"\s+", " ", s)


def _num(s: str) -> Optional[float]:
    try:
        return float(s.replace(",", ".").replace(" ", ""))
    except Exception:
        return None


def matches(key: str, user: Optional[str]) -> bool:
    """Yopiq savol: kalit '|' bilan bir nechta to'g'ri variantni qabul qiladi."""
    if user is None or str(user).strip() == "":
        return False
    u = _norm(user)
    for alt in str(key).split("|"):
        a = _norm(alt)
        if a == u:
            return True
        na, nu = _num(a), _num(u)
        if na is not None and nu is not None and abs(na - nu) < 1e-9:
            return True
    return False


def score_attempt(key: dict, ans: dict):
    resp, details = [], []
    for q in range(1, 46):
        k, u = key[str(q)], ans.get(str(q))
        if q <= 35:
            ok = u is not None and str(u).upper() == str(k).upper()
            resp.append(1 if ok else 0)
            details.append({"q": q, "type": "choice", "correct": k, "user": u, "ok": ok})
        else:
            parts = []
            for p in ("a", "b"):
                uu = u.get(p) if isinstance(u, dict) else None
                ok = matches(k[p], uu)
                resp.append(1 if ok else 0)
                parts.append({"part": p, "correct": k[p].split("|")[0], "user": uu, "ok": ok})
            details.append({"q": q, "type": "open", "parts": parts, "ok": all(x["ok"] for x in parts)})
    return resp, details


# ---------------------------------------------------------------- Rasch
def _sig(x):
    return 1.0 / (1.0 + np.exp(-x))


def calibrate(R: np.ndarray) -> np.ndarray:
    n, k = R.shape
    if n < MIN_CALIBRATION:
        return B0.copy()
    r = R.sum(1)
    mask = (r > 0) & (r < k)
    if mask.sum() < MIN_CALIBRATION:
        return B0.copy()
    Rr = R[mask]
    m = Rr.shape[0]
    s = np.clip(Rr.sum(0), 0.5, m - 0.5)
    rr = Rr.sum(1)
    b = np.log((m - s) / s)
    b -= b.mean()
    th = np.log(rr / (k - rr))
    for _ in range(40):
        P = _sig(th[:, None] - b[None, :])
        Wm = P * (1 - P)
        th = np.clip(th + np.clip((rr - P.sum(1)) / np.maximum(Wm.sum(1), 1e-3), -1, 1), -6, 6)
        P = _sig(th[:, None] - b[None, :])
        Wm = P * (1 - P)
        b = b + np.clip((P.sum(0) - s) / np.maximum(Wm.sum(0), 1e-3), -1, 1)
        b -= b.mean()
    b = b * (k - 1) / k  # JMLE siljishini tuzatish
    b = b - b.mean() + B0.mean()
    return (m * b + SHRINK_K * B0) / (m + SHRINK_K)


def estimate_theta(R: np.ndarray, b: np.ndarray) -> np.ndarray:
    total = W.sum()
    target = np.clip(R @ W, 0.02 * total, 0.98 * total)
    th = np.zeros(R.shape[0])
    for _ in range(60):
        P = _sig(th[:, None] - b[None, :])
        f = target - P @ W
        d = (P * (1 - P)) @ W
        th = np.clip(th + np.clip(f / np.maximum(d, 1e-6), -1, 1), -6, 6)
    return th


def grade_test(key: dict, answers_list: list[dict]) -> list[dict]:
    """Har bir urinish uchun natija lug'atini qaytaradi (kiritilgan tartibda)."""
    if not answers_list:
        return []
    scored = [score_attempt(key, a or {}) for a in answers_list]
    R = np.array([s[0] for s in scored], dtype=float)
    b = calibrate(R)
    th = estimate_theta(R, b)
    out = []
    for i, (resp, details) in enumerate(scored):
        raw = float(np.dot(R[i], W))
        percent = percent_for_score(raw)
        correct_q = sum(1 for d in details if d["ok"])
        out.append({
            "raw": round(raw, 2),
            "max": round(MAX_SCORE, 2),
            "theta": round(float(th[i]), 3),
            "percent": percent,
            "level": level_for(raw, correct_q, len(details)),
            "details": details,
            "correct": correct_q,
        })
    return out


# ---------------------------------------------------------------- sana va motivatsiya
def add_years(d: date, years: int) -> date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:  # 29-fevral
        return d.replace(year=d.year + years, day=28)


MOT = {
    "uz": {
        "gen": [
            "Bugungi mehnat — ertangi muvaffaqiyat poydevori. 🌱",
            "Har kuni 1% yaxshilansangiz, bir yilda 37 barobar kuchli bo'lasiz. 📈",
            "Bilim — eng ishonchli sarmoya. 📚",
            "Xato qilishdan qo'rqmang — ular eng yaxshi ustoz. 💪",
            "Maqsad aniq bo'lsa, yo'l o'zi topiladi. 🎯",
        ],
        "good": [
            "Barakalla! Siz katta yutuqqa erishdingiz, to'xtamang! 🏆",
            "Ajoyib natija! Yanada yuqori cho'qqilar sizni kutmoqda. 🚀",
            "Mehnatingiz o'z samarasini berdi — faxrlansa arziydi! 🌟",
            "Zo'r! Endi keyingi darajaga qarab olg'a! 🔥",
        ],
        "low": [
            "Hali hammasi oldinda — xatolar ustida ishlang va yana urinib ko'ring! 💪",
            "Sertifikat ozgina yetmadi. Har bir mashq sizni yaqinlashtiradi! 🎯",
            "Yiqilmaslik emas, qayta turish muhim. Yana bir bor harakat qiling! 🌱",
            "Natija vaqtinchalik, bilim doimiy. Davom eting! 📚",
        ],
    },
    "ru": {
        "gen": [
            "Сегодняшний труд — фундамент завтрашнего успеха. 🌱",
            "Улучшайтесь на 1% в день — и за год станете в 37 раз сильнее. 📈",
            "Знания — самая надёжная инвестиция. 📚",
            "Не бойтесь ошибок — они лучшие учителя. 💪",
            "Если цель ясна, путь найдётся. 🎯",
        ],
        "good": [
            "Браво! Вы достигли отличного результата, не останавливайтесь! 🏆",
            "Прекрасный результат! Новые вершины ждут вас. 🚀",
            "Ваш труд принёс плоды — это повод для гордости! 🌟",
            "Отлично! Вперёд, к следующему уровню! 🔥",
        ],
        "low": [
            "Всё ещё впереди — поработайте над ошибками и попробуйте снова! 💪",
            "До сертификата совсем чуть-чуть. Каждая тренировка приближает вас! 🎯",
            "Важно не то, чтобы не упасть, а то, чтобы встать. Попробуйте ещё раз! 🌱",
            "Результат временный, знания — навсегда. Продолжайте! 📚",
        ],
    },
    "en": {
        "gen": [
            "Today's effort is the foundation of tomorrow's success. 🌱",
            "Improve 1% every day and you'll be 37 times better in a year. 📈",
            "Knowledge is the most reliable investment. 📚",
            "Don't fear mistakes — they are the best teachers. 💪",
            "When the goal is clear, the way appears. 🎯",
        ],
        "good": [
            "Well done! You've achieved a great result — keep going! 🏆",
            "Excellent! Even higher peaks are waiting for you. 🚀",
            "Your hard work paid off — be proud! 🌟",
            "Great! Onward to the next level! 🔥",
        ],
        "low": [
            "The best is yet to come — review your mistakes and try again! 💪",
            "So close to a certificate. Every practice brings you nearer! 🎯",
            "It's not about never falling, it's about getting back up. 🌱",
            "Results are temporary, knowledge is permanent. Keep going! 📚",
        ],
    },
}


def motivation(lang: str, kind: str = "gen", day: Optional[date] = None, salt: int = 0) -> str:
    """Har kuni boshqa motivatsiya (kun tartib raqamiga qarab)."""
    lst = MOT.get(lang, MOT["uz"])[kind]
    day = day or date.today()
    return lst[(day.toordinal() + salt) % len(lst)]


import json
import urllib.request


def gemini_check_open_parts(
    items: list[dict],
    api_key: str,
    model: str = "gemini-2.5-flash",
    timeout: int = 25,
) -> dict[tuple[int, str], bool] | None:
    """
    items: [{"q": 36, "part": "a", "key": "Samarqand|Samarqand shahri", "user": "samrqand"}]
    Qaytaradi: {(q, part): bool} yoki API ishlamasa None.
    """
    if not api_key or not items:
        return None

    prompt = (
        "Siz imtihon tekshiruvchisiz. Foydalanuvchi javobini kalit (bir nechta variant '|' bilan "
        "ajratilgan bo'lishi mumkin) bilan solishtiring. Imloviy xatolar, kelishik/qo'shimcha "
        "farqlari, katta-kichik harf, sonlarda vergul/nuqta va mazmunan bir xil javoblarni "
        "TO'G'RI (true) deb hisoblang. Faqat JSON qaytaring:\n"
        '{"results":[{"q":36,"part":"a","ok":true}]}\n\n'
        + json.dumps({"items": items}, ensure_ascii=False)
    )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0,
            "responseMimeType": "application/json",
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.S)
        parsed = json.loads(text)
        out: dict[tuple[int, str], bool] = {}
        for row in parsed.get("results", []):
            q = int(row["q"])
            part = str(row["part"]).lower()
            out[(q, part)] = bool(row["ok"])
        return out
    except Exception as e:
        logging.getLogger("rash").warning("gemini_check_open_parts xatosi: %s", e)
        return None


# def rebuild_result_from_resp(key: dict, ans: dict, resp: list[int], details: list[dict], theta: float) -> dict:
#     """Gemini o'zgartirgan 0/1 javoblar massividan raw, percent, level va details ni qayta hisoblaydi."""
#     R_row = np.array(resp, dtype=float)
#     raw = float(np.dot(R_row, W))
#     percent = percent_for_score(raw)
#     correct_q = sum(1 for d in new_details if d["ok"])
#     return {
#         "raw": round(raw, 2),
#         "max": round(MAX_SCORE, 2),
#         "theta": round(float(theta), 3),
#         "percent": percent,
#         "level": level_for(raw, correct_q, len(new_details)),
#         "details": new_details,
#         "correct": correct_q,
#     }
#
#     resp_map: dict[tuple[int, Optional[str]], int] = {}
#     idx = 0
#     for q in range(1, 46):
#         if q <= 35:
#             resp_map[(q, None)] = int(resp[idx])
#             idx += 1
#         else:
#             for p in ("a", "b"):
#                 resp_map[(q, p)] = int(resp[idx])
#                 idx += 1
#
#     new_details = []
#     for d in details:
#         if d.get("type") == "open":
#             q = d["q"]
#             parts = []
#             for p_item in d["parts"]:
#                 p = p_item["part"]
#                 ok = bool(resp_map.get((q, p), 0))
#                 parts.append({**p_item, "ok": ok})
#             new_details.append({**d, "parts": parts, "ok": all(x["ok"] for x in parts)})
#         else:
#             new_details.append(d)
#
#     return {
#         "raw": round(raw, 2),
#         "max": round(MAX_SCORE, 2),
#         "theta": round(float(theta), 3),
#         "percent": percent,
#         "level": level_for(raw),
#         "details": new_details,
#         "correct": sum(1 for d in new_details if d["ok"]),
#     }





def rebuild_result_from_resp(key: dict, ans: dict, resp: list[int], details: list[dict], theta: float) -> dict:
    """Gemini o'zgartirgan 0/1 javoblar massividan raw, percent, level va details ni qayta hisoblaydi."""
    R_row = np.array(resp, dtype=float)
    raw = float(np.dot(R_row, W))
    percent = percent_for_score(raw)

    resp_map: dict[tuple[int, Optional[str]], int] = {}
    idx = 0
    for q in range(1, 46):
        if q <= 35:
            resp_map[(q, None)] = int(resp[idx])
            idx += 1
        else:
            for p in ("a", "b"):
                resp_map[(q, p)] = int(resp[idx])
                idx += 1

    new_details = []
    for d in details:
        if d.get("type") == "open":
            q = d["q"]
            parts = []
            for p_item in d["parts"]:
                p = p_item["part"]
                ok = bool(resp_map.get((q, p), 0))
                parts.append({**p_item, "ok": ok})
            new_details.append({**d, "parts": parts, "ok": all(x["ok"] for x in parts)})
        else:
            new_details.append(d)

    correct_q = sum(1 for d in new_details if d["ok"])
    return {
        "raw": round(raw, 2),
        "max": round(MAX_SCORE, 2),
        "theta": round(float(theta), 3),
        "percent": percent,
        "level": level_for(raw, correct_q, len(new_details)),
        "details": new_details,
        "correct": correct_q,
    }