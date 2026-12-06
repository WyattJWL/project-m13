# -*- coding: utf-8 -*-
"""PDF du Tome 0 : python3 tome0/build_pdf.py -> tome0/PROJECT-M13_Tome0_complet.pdf"""
import glob, os, re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, PageBreak, Paragraph, SimpleDocTemplate, Spacer

HERE = os.path.dirname(os.path.abspath(__file__))
D = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("S", D + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SB", D + "DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("SI", D + "DejaVuSerif-Italic.ttf") if os.path.exists(D + "DejaVuSerif-Italic.ttf") else TTFont("SI", D + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("SBI", D + "DejaVuSerif-BoldItalic.ttf") if os.path.exists(D + "DejaVuSerif-BoldItalic.ttf") else TTFont("SBI", D + "DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFontFamily("S", normal="S", bold="SB", italic="SI", boldItalic="SBI")

ss = getSampleStyleSheet()
body = ParagraphStyle("b", parent=ss["Normal"], fontName="S", fontSize=9.6, leading=14.2, alignment=TA_JUSTIFY, spaceAfter=5)
dialog = ParagraphStyle("d", parent=body, leftIndent=0)
title = ParagraphStyle("t", parent=ss["Title"], fontName="SB", fontSize=24, leading=29, alignment=TA_CENTER)
sub = ParagraphStyle("s", parent=ss["Normal"], fontName="SI", fontSize=11, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#555555"))
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="SB", fontSize=16, leading=20, alignment=TA_CENTER, spaceBefore=4, spaceAfter=10)
kicker = ParagraphStyle("k", parent=ss["Normal"], fontName="S", fontSize=9, alignment=TA_CENTER, textColor=colors.HexColor("#777777"), spaceAfter=2)
date = ParagraphStyle("da", parent=ss["Normal"], fontName="SI", fontSize=9, alignment=TA_CENTER, textColor=colors.HexColor("#555555"), spaceAfter=10)


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return t.replace("ᵉ", "e").replace("ᵈ", "d")


story = [Spacer(1, 40 * mm), Paragraph("PROJECT-M13", title), Spacer(1, 4 * mm),
         Paragraph("TOME 0", sub), Spacer(1, 2 * mm), Paragraph("LE TREIZE FÉVRIER", ParagraphStyle("x", parent=sub, fontName="SB", fontSize=14)),
         Spacer(1, 30 * mm), Paragraph("Février 1981 – décembre 1991", sub), PageBreak()]
for path in sorted(glob.glob(os.path.join(HERE, "chapitre_*.md"))):
    lines = open(path, encoding="utf-8").read().splitlines()
    first = True
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("(fin du chapitre"):
            continue
        if s.startswith("# PROJECT-M13"):
            continue
        if s.startswith("## Chapitre"):
            story.append(Paragraph(s[3:].upper(), kicker))
            continue
        if s.startswith("# "):
            story.append(Paragraph(inline(s[2:]), h1))
            continue
        if s == "---":
            story.append(Spacer(1, 3 * mm))
            story.append(HRFlowable(width="30%", thickness=0.5, color=colors.HexColor("#999999"), hAlign="CENTER"))
            story.append(Spacer(1, 3 * mm))
            continue
        if re.match(r"^\*[^*].*\*$", s) and len(s) < 80 and not s.startswith("*Il ") and first:
            story.append(Paragraph(inline(s), date))
            first = False
            continue
        story.append(Paragraph(inline(s), body))
    story.append(PageBreak())

doc = SimpleDocTemplate(os.path.join(HERE, "PROJECT-M13_Tome0_complet.pdf"), pagesize=A5,
                        topMargin=20 * mm, bottomMargin=20 * mm, leftMargin=17 * mm, rightMargin=17 * mm,
                        title="PROJECT-M13 - Tome 0 : Le Treize Février", author="Wyatt")
doc.build(story)
print("ok")
