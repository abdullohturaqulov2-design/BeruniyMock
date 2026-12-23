# """Test yakunlanganda adminga yuboriladigan PDF hisobot (reportlab)."""
# from __future__ import annotations
#
# from io import BytesIO
# from xml.sax.saxutils import escape
#
# from reportlab.lib import colors
# from reportlab.lib.pagesizes import A4
# from reportlab.lib.styles import ParagraphStyle
# from reportlab.lib.units import mm
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
#
# from .config import FONT_DIR
#
# _registered = False
#
#
# def _fonts():
#     global _registered
#     if not _registered:
#         pdfmetrics.registerFont(TTFont("DV", str(FONT_DIR / "DejaVuSans.ttf")))
#         pdfmetrics.registerFont(TTFont("DV-B", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
#         _registered = True
#
#
# def fmt_dur(sec: int) -> str:
#     sec = int(sec or 0)
#     return f"{sec // 3600}:{(sec % 3600) // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"
#
#
# def build_report(test: dict, rows: list[dict]) -> bytes:
#     """test: code,title,started,finished ; rows: rank,name,username,correct,percent,level,time_sec"""
#     _fonts()
#     buf = BytesIO()
#     doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
#                             title=f"Test {test['code']} natijalari")
#     h1 = ParagraphStyle("h1", fontName="DV-B", fontSize=18, textColor=colors.HexColor("#12285c"), spaceAfter=6)
#     p = ParagraphStyle("p", fontName="DV", fontSize=10, leading=14)
#     cell = ParagraphStyle("c", fontName="DV", fontSize=8.5, leading=10)
#
#     n = len(rows)
#     pcts = [r["percent"] or 0 for r in rows]
#     levels: dict[str, int] = {}
#     for r in rows:
#         levels[r["level"] or "—"] = levels.get(r["level"] or "—", 0) + 1
#     certs = sum(1 for r in rows if r["level"])
#
#     s = [Paragraph(f"BeruniyRashMock — {escape(str(test['code']))} kodli test hisoboti", h1),
#          Paragraph(escape(test.get("title") or ""), p),
#          Paragraph(f"Boshlangan: {test.get('started', '-')} &nbsp;|&nbsp; Yakunlangan: {test.get('finished', '-')}", p),
#          Spacer(1, 4 * mm),
#          Paragraph(f"<b>Ishtirokchilar:</b> {n} &nbsp; <b>O'rtacha:</b> {sum(pcts) / n:.1f}% &nbsp; "
#                    f"<b>Eng yuqori:</b> {max(pcts):.1f}% &nbsp; <b>Eng past:</b> {min(pcts):.1f}% &nbsp; "
#                    f"<b>Sertifikat olganlar:</b> {certs}" if n else "Ishtirokchilar bo'lmadi.", p),
#          Spacer(1, 3 * mm)]
#     if levels:
#         order = ["A+", "A", "B+", "B", "C+", "C", "—"]
#         data = [["Daraja"] + [k for k in order if k in levels], ["Soni"] + [str(levels[k]) for k in order if k in levels]]
#         t = Table(data, hAlign="LEFT")
#         t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 9), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8ecf8")),
#                                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c0d8")), ("ALIGN", (1, 0), (-1, -1), "CENTER")]))
#         s += [t, Spacer(1, 5 * mm)]
#     # if rows:
#     #     data = [["O'rin", "Ism familiya", "Username", "To'g'ri", "Foiz", "Daraja", "Vaqt"]]
#     #     for r in rows:
#     #         data.append([str(r["rank"]), Paragraph(escape(r["name"]), cell), Paragraph(escape(r.get("username") or "-"), cell),
#     #                      str(r["correct"]), f"{r['percent']:.1f}%", r["level"] or "—", fmt_dur(r["time_sec"])])
#     #     t = Table(data, repeatRows=1, colWidths=[14 * mm, 58 * mm, 38 * mm, 16 * mm, 18 * mm, 16 * mm, 18 * mm])
#     #     t.setStyle(TableStyle([
#     #         ("FONT", (0, 0), (-1, -1), "DV", 8.5), ("FONT", (0, 0), (-1, 0), "DV-B", 8.5),
#     #         ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12285c")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
#     #         ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f5fb")]),
#     #         ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c9cfe3")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
#     #     ]))
#     #     s.append(t)
#     # doc.build(s)
#
#     if rows:
#         data = [["O'rin", "Ism familiya", "Username", "To'g'ri", "Foiz", "Daraja", "Sertifikat", "Vaqt"]]
#         for r in rows:
#             att_id = r.get("attempt_id")
#             code_str = test.get("code", "")
#             cert = (
#                     r.get("cert_code")
#                     or r.get("certificate_code")
#                     or (f"CERT-{code_str}-{att_id}" if r.get("level") and att_id else (
#                 "—" if not r.get("level") else f"CERT-{code_str}"))
#             )
#             data.append([
#                 str(r["rank"]),
#                 Paragraph(escape(r["name"]), cell),
#                 Paragraph(escape(r.get("username") or "-"), cell),
#                 str(r["correct"]),
#                 f"{r['percent']:.1f}%",
#                 r["level"] or "—",
#                 Paragraph(escape(str(cert)), cell),
#                 fmt_dur(r["time_sec"]),
#             ])
#         t = Table(data, repeatRows=1,
#                   colWidths=[12 * mm, 48 * mm, 30 * mm, 14 * mm, 16 * mm, 14 * mm, 34 * mm, 16 * mm])
#         t.setStyle(TableStyle([
#             ("FONT", (0, 0), (-1, -1), "DV", 8.5), ("FONT", (0, 0), (-1, 0), "DV-B", 8.5),
#             ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12285c")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
#             ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f5fb")]),
#             ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c9cfe3")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
#         ]))
#         s.append(t)
#     doc.build(s)
#     return buf.getvalue()



"""Test yakunlanganda adminga yuboriladigan PDF hisobot (reportlab)."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from .config import FONT_DIR

_FONT_REG = "Helvetica"
_FONT_BOLD = "Helvetica-Bold"
_fonts_loaded = False


def _fonts() -> tuple[str, str]:
    global _FONT_REG, _FONT_BOLD, _fonts_loaded
    if _fonts_loaded:
        return _FONT_REG, _FONT_BOLD

    candidates = [
        (Path(FONT_DIR) / "DejaVuSans.ttf", Path(FONT_DIR) / "DejaVuSans-Bold.ttf"),
        (Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
         Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")),
    ]
    for reg_path, bold_path in candidates:
        try:
            if reg_path.is_file():
                pdfmetrics.registerFont(TTFont("DV", str(reg_path)))
                _FONT_REG = "DV"
                if bold_path.is_file():
                    pdfmetrics.registerFont(TTFont("DV-B", str(bold_path)))
                    _FONT_BOLD = "DV-B"
                else:
                    _FONT_BOLD = "DV"
                break
        except Exception:
            continue

    _fonts_loaded = True
    return _FONT_REG, _FONT_BOLD


def fmt_dur(sec: int) -> str:
    sec = int(sec or 0)
    return f"{sec // 3600}:{(sec % 3600) // 60:02d}:{sec % 60:02d}" if sec >= 3600 else f"{sec // 60}:{sec % 60:02d}"


def build_report(test: dict, rows: list[dict]) -> bytes:
    """test: code,title,started,finished ; rows: rank,name,username,correct,percent,level,time_sec"""
    font_reg, font_bold = _fonts()
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
        title=f"Test {test['code']} natijalari"
    )
    h1 = ParagraphStyle("h1", fontName=font_bold, fontSize=18, textColor=colors.HexColor("#12285c"), spaceAfter=6)
    p = ParagraphStyle("p", fontName=font_reg, fontSize=10, leading=14)
    cell = ParagraphStyle("c", fontName=font_reg, fontSize=8.5, leading=10)

    n = len(rows)
    pcts = [r["percent"] or 0 for r in rows]
    levels: dict[str, int] = {}
    for r in rows:
        levels[r["level"] or "—"] = levels.get(r["level"] or "—", 0) + 1
    certs = sum(1 for r in rows if r["level"])

    s = [
        Paragraph(f"BeruniyRashMock — {escape(str(test['code']))} kodli test hisoboti", h1),
        Paragraph(escape(test.get("title") or ""), p),
        Paragraph(f"Boshlangan: {test.get('started', '-')} &nbsp;|&nbsp; Yakunlangan: {test.get('finished', '-')}", p),
        Spacer(1, 4 * mm),
        Paragraph(
            f"<b>Ishtirokchilar:</b> {n} &nbsp; <b>O'rtacha:</b> {sum(pcts) / n:.1f}% &nbsp; "
            f"<b>Eng yuqori:</b> {max(pcts):.1f}% &nbsp; <b>Eng past:</b> {min(pcts):.1f}% &nbsp; "
            f"<b>Sertifikat olganlar:</b> {certs}" if n else "Ishtirokchilar bo'lmadi.",
            p,
        ),
        Spacer(1, 3 * mm),
    ]
    if levels:
        order = ["A+", "A", "B+", "B", "C+", "C", "—"]
        data = [["Daraja"] + [k for k in order if k in levels], ["Soni"] + [str(levels[k]) for k in order if k in levels]]
        t = Table(data, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("FONT", (0, 0), (-1, -1), font_reg, 9),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8ecf8")),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c0d8")),
            ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ]))
        s += [t, Spacer(1, 5 * mm)]

    if rows:
        data = [["O'rin", "Ism familiya", "Username", "To'g'ri", "Foiz", "Daraja", "Sertifikat", "Vaqt"]]
        for r in rows:
            att_id = r.get("attempt_id")
            code_str = test.get("code", "")
            cert = (
                r.get("cert_code")
                or r.get("certificate_code")
                or (f"CERT-{code_str}-{att_id}" if r.get("level") and att_id else (
                    "—" if not r.get("level") else f"CERT-{code_str}"
                ))
            )
            data.append([
                str(r["rank"]),
                Paragraph(escape(r["name"]), cell),
                Paragraph(escape(r.get("username") or "-"), cell),
                str(r["correct"]),
                f"{r['percent']:.1f}%",
                r["level"] or "—",
                Paragraph(escape(str(cert)), cell),
                fmt_dur(r["time_sec"]),
            ])
        t = Table(
            data, repeatRows=1,
            colWidths=[12 * mm, 48 * mm, 30 * mm, 14 * mm, 16 * mm, 14 * mm, 34 * mm, 16 * mm],
        )
        t.setStyle(TableStyle([
            ("FONT", (0, 0), (-1, -1), font_reg, 8.5),
            ("FONT", (0, 0), (-1, 0), font_bold, 8.5),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12285c")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f5fb")]),
            ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c9cfe3")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        s.append(t)
    doc.build(s)
    return buf.getvalue()

