"""1-page PDF summary. Numbers are read from the recalculated model."""
from pathlib import Path
from openpyxl import load_workbook
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Table, TableStyle, Image, Spacer)
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB")

wb = load_workbook(ROOT / "model" / "qc_unit_economics.xlsx", data_only=True)
def get(sheet, key):
    for row in wb[sheet].iter_rows(min_row=5, values_only=True):
        if row[0] == key:
            return row[2:5]
    raise KeyError(key)

INK, INK2, NAVY = colors.HexColor("#191919"), colors.HexColor("#555555"), colors.HexColor("#1F3864")
h1 = ParagraphStyle("h1", fontName="DVB", fontSize=15.5, leading=19, textColor=NAVY)
sub = ParagraphStyle("sub", fontName="DV", fontSize=9.5, leading=12, textColor=INK2)
h2 = ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=14, textColor=NAVY, spaceBefore=4, spaceAfter=2)
body = ParagraphStyle("b", fontName="DV", fontSize=11, leading=13.6, textColor=INK)
bullet = ParagraphStyle("bl", parent=body, leftIndent=10, bulletIndent=0, spaceAfter=1.5)
small = ParagraphStyle("s", fontName="DV", fontSize=8, leading=10, textColor=INK2)
cell = ParagraphStyle("c", fontName="DV", fontSize=9, leading=11, textColor=INK)
cellb = ParagraphStyle("cb", parent=cell, fontName="DVB")

def sg(v, d=0):
    return f"{v:+,.{d}f}".replace("-", "−")

opsd, nr, ucm = get("Calibration", "opsd"), get("Calibration", "net_rev"), get("Break-even", "unit_cm")
eb, be_s, be_f = get("Calibration", "ebitda_rep"), get("Break-even", "be_store"), get("Break-even", "be_full")
pay = get("Store P&L", "payback")
pay_full = get("Store P&L", "payback_full")
fmt_n = lambda v: f"{v:,.0f}" if isinstance(v, (int, float)) else "not reachable"
fmt_pay = lambda v: f"~{v:.0f} months" if isinstance(v, (int, float)) else "never at today's density"

rows = [["₹ per order (latest quarter)", "Blinkit Q2 FY27", "Instamart Q2 FY27", "Zepto Q4 FY26"],
        ["Orders per store per day", *[fmt_n(v) for v in opsd]],
        ["Net revenue kept per order", *[f"₹{v:,.0f}" for v in nr]],
        ["Contribution per order before store fixed costs", *[f"₹{sg(v,2)}" for v in ucm]],
        ["Adjusted EBITDA per order (reported)", *[f"₹{sg(v,1)}" for v in eb]],
        ["Break-even orders/day: store / fully loaded", *[f"{fmt_n(a)} / {fmt_n(b)}" if isinstance(a,(int,float)) else "not reachable" for a, b in zip(be_s, be_f)]],
        ["Store-level payback on ₹2.5 Cr capex (before head-office costs)", *[fmt_pay(v) for v in pay]],
        ["Fully-loaded payback (after head-office costs)", *[fmt_pay(v) if isinstance(v,(int,float)) else "never" for v in pay_full]]]
tbl = Table([[Paragraph(c, cellb if i == 0 or j == 0 else cell) for j, c in enumerate(r)] for i, r in enumerate(rows)],
            colWidths=[66 * mm, 37 * mm, 37 * mm, 37 * mm])
tbl.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E1F2")),
                         ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#BFBFBF")),
                         ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 2),
                         ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))

W = A4[0] - 2 * 14 * mm
img_w = 112 * mm
lev = []
for row in wb["Sensitivity"].iter_rows(values_only=True):
    if isinstance(row[1], str) and ("+10%" in row[1] or "−10%" in row[1]) and isinstance(row[2], (int, float)):
        lev.append([row[1].replace(" +10%", " +10%").replace("Orders/store/day", "Orders/store/day"), *row[2:5]])
lev.sort(key=lambda r: -r[1])
lt = [[Paragraph("<b>₹/order gain from a 10% improvement</b>", cell), Paragraph("<b>Blk</b>", cell), Paragraph("<b>IM</b>", cell), Paragraph("<b>Zep</b>", cell)]]
for name, b, i, z in lev:
    lt.append([Paragraph(name, cell), *[Paragraph(f"₹{v:.1f}", cell) for v in (b, i, z)]])
levtbl = Table(lt, colWidths=[34 * mm, 11 * mm, 11 * mm, 11 * mm])
levtbl.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E1F2")),
                            ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#E2EFDA")),
                            ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#BFBFBF")),
                            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.5),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
charts = Table([[Image(str(ROOT / "charts/2_breakeven_density.png"), width=img_w, height=img_w * 750 / 1350), levtbl]],
               colWidths=[img_w + 3 * mm, W - img_w - 3 * mm])
charts.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))

story = [
    Paragraph("Quick-commerce dark-store unit economics: Blinkit vs Instamart vs Zepto", h1),
    Paragraph("Mausam Madhesia · IIT Bombay · Independent analysis from public filings · Data as of 2 Dec 2026", sub),
    Spacer(1, 5),
    Paragraph("<b>Question:</b> what does one order and one dark store earn, how busy must a store be to break even, "
              "and which lever should management pull first?", body),
    Spacer(1, 4),
    tbl,
    Spacer(1, 4),
    charts,
    Paragraph("What a founder or CFO should take from this", h2),
    Paragraph("<b>Basket economics beat density.</b> Zepto's stores are ~25% busier than Blinkit's, yet each order loses ₹6 "
              "before store fixed costs. More orders deepen the loss. The fix is gross profit per order.", bullet, bulletText="1"),
    Paragraph("<b>Monetisation first, rent last.</b> +10% net revenue per order is worth ₹7–14/order; −10% rent is worth "
              "₹0.6–1.2/order.", bullet, bulletText="2"),
    Paragraph("<b>Blinkit is profitable but thin:</b> 12% above fully-loaded break-even. Density alone reaches ~2.2% "
              "EBITDA vs its 6% target, so ~₹20/order must come from ads, private label or fees.", bullet, bulletText="3"),
    Paragraph("<b>Instamart:</b> 2.3× scale cuts overhead from ₹62 to ₹27/order, but contribution must still rise ~₹37/order. "
              "Fill existing stores (break-even 1,800 vs 1,192 today) before adding many more.", bullet, bulletText="4"),
    Paragraph("Method & limits", h2),
    Paragraph("55 sourced inputs, each tagged Reported / Derived / Estimate. Compared in ₹ per order because NOV, GOV and NRV "
              "differ. Calibrated so contribution and EBITDA match each filing exactly; costs no company discloses (rent, "
              "staff, delivery for Blinkit/Instamart) are estimates, and the unexplained remainder is shown as a residual. "
              "Excel model: 802 live formulas, Bear/Base/Bull scenarios, sensitivity grids. Zepto is one period earlier (private).", body),
    Spacer(1, 3),
    Paragraph("Sources: Eternal Q1–Q2 FY27 shareholder letters (via HDFC Securities table); Swiggy Q2 FY27 shareholder letter & "
              "press release; Zepto UDRHP-I (June 2026); Upstox, Spherical Insights, Financial Express (rent, wage, rider-pay ranges). "
              "Not affiliated with any company named. Not investment advice.", small),
]
doc = SimpleDocTemplate(str(ROOT / "onepager" / "qc_unit_economics_onepager.pdf"), pagesize=A4,
                        leftMargin=14 * mm, rightMargin=14 * mm, topMargin=12 * mm, bottomMargin=10 * mm,
                        title="Quick-commerce dark-store unit economics — one-pager", author="Mausam Madhesia")
(ROOT / "onepager").mkdir(exist_ok=True)
doc.build(story)
print("ok")
