"""Builds qc_unit_economics.xlsx — quick-commerce dark-store unit economics model.
All results are live Excel formulas; inputs live only on the Assumptions sheet."""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter

from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "model" / "qc_unit_economics.xlsx"
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLACK = Font(name=F, color="000000")
GREEN = Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
HDR = Font(name=F, bold=True, color="FFFFFF")
HDR_FILL = PatternFill("solid", fgColor="1F3864")
SEC_FILL = PatternFill("solid", fgColor="D9E1F2")
KEY_FILL = PatternFill("solid", fgColor="FFFF00")
EST_FILL = PatternFill("solid", fgColor="FCE4D6")   # estimate rows
THIN = Side(style="thin", color="BFBFBF")
RUPEE = '"₹"#,##0.0;("₹"#,##0.0);"-"'
RUPEE0 = '"₹"#,##0;("₹"#,##0);"-"'
NUM0 = '#,##0;(#,##0);"-"'
NUM1 = '#,##0.0;(#,##0.0);"-"'
NUM2 = '#,##0.00;(#,##0.00);"-"'
PCT = '0.0%;(0.0%);"-"'

PLAYERS = ["Blinkit", "Instamart", "Zepto"]
PC = {"Blinkit": "C", "Instamart": "D", "Zepto": "E"}   # player columns on Assumptions & Calibration

wb = Workbook()

def header(ws, row, labels, widths=None):
    for i, lab in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font, c.fill = HDR, HDR_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w

def section(ws, row, text, ncols):
    for col in range(1, ncols + 1):
        ws.cell(row=row, column=col).fill = SEC_FILL
    ws.cell(row=row, column=1, value=text).font = BOLD

# ---------------------------------------------------------------- Sources
src = wb.active
src.title = "Sources"
src["A1"] = "Data register — every reported, derived and estimated figure used in this model"
src["A1"].font = Font(name=F, bold=True, size=12)
src["A2"] = "Tags: Reported = company filing / shareholder letter (or broker table reproducing it); Reported (UDRHP) = Zepto's SEBI prospectus; Derived = arithmetic on reported figures; Estimate = not disclosed by any company — press/industry range or analyst assumption."
src["A2"].font = Font(name=F, italic=True)
cols = ["id", "player", "metric", "period", "value", "unit", "tag", "source", "url", "source_date", "note"]
header(src, 4, [c.replace("_", " ").title() for c in cols], [6, 11, 34, 14, 22, 14, 16, 40, 50, 12, 50])
with open(ROOT / "data" / "data_register.csv", encoding="utf-8") as f:
    for r, row in enumerate(csv.DictReader(f), 5):
        for ci, key in enumerate(cols, 1):
            v = row[key]
            try:
                v = float(v) if key == "value" and "," not in v else v
            except ValueError:
                pass
            if isinstance(v, str) and v.startswith(("=", "-", "+")) and key != "value":
                v = "Calc: " + v.lstrip("=")
            c = src.cell(row=r, column=ci, value=v)
            c.font = BLACK
            c.alignment = Alignment(wrap_text=key in ("metric", "source", "note"), vertical="top")
src.freeze_panes = "A5"

# ---------------------------------------------------------------- Assumptions
A = wb.create_sheet("Assumptions")
A["A1"] = "ASSUMPTIONS — the only sheet with typed-in numbers. Change a blue cell and every other sheet updates."
A["A1"].font = Font(name=F, bold=True, size=12)
A["A2"] = ("Colour key: blue text = typed input · black = formula · peach fill = ESTIMATE (not disclosed by any company) · "
           "yellow fill = key lever. Each player's latest disclosed quarter is used (Zepto = Q4 FY26, its latest filing; "
           "Blinkit/Instamart = Q2 FY27), so the Zepto column is one quarter-pair earlier — see Tag/Source.")
A["A2"].font = Font(name=F, italic=True)
A["A2"].alignment = Alignment(wrap_text=True)
A.merge_cells("A2:H2")
A.row_dimensions[2].height = 45
header(A, 4, ["ID", "Item", "Blinkit", "Instamart", "Zepto", "Unit", "Tag", "Source / note"],
       [7, 46, 13, 13, 13, 16, 15, 80])

ROW = {}  # key -> row number on Assumptions

def arow(r, key, label, vals, unit, tag, note, fmt=NUM1, estimate=False, key_lever=False):
    """vals: dict player -> number | '=formula' | text | None"""
    ROW[key] = r
    A.cell(row=r, column=1, value=key).font = Font(name=F, color="808080", size=8)
    A.cell(row=r, column=2, value=label).font = BLACK
    for p in PLAYERS:
        v = vals.get(p)
        c = A[f"{PC[p]}{r}"]
        if v is None:
            c.value = "n/a"
            c.font = Font(name=F, color="808080")
            c.alignment = Alignment(horizontal="center")
            continue
        c.value = v
        is_formula = isinstance(v, str) and v.startswith("=")
        c.font = BLACK if is_formula else BLUE
        if not isinstance(v, str) or is_formula:
            c.number_format = fmt
        if estimate:
            c.fill = EST_FILL
        if key_lever:
            c.fill = KEY_FILL
    A.cell(row=r, column=6, value=unit).font = BLACK
    A.cell(row=r, column=7, value=tag).font = BLACK
    n = A.cell(row=r, column=8, value=("Calc: " + note.lstrip("=")) if note.startswith("=") else note)
    n.font, n.alignment = BLACK, Alignment(wrap_text=True, vertical="top")

r = 5
section(A, r, "1. Period & scale (reported)", 8); r += 1
arow(r, "period", "Period used", {"Blinkit": "Q2 FY27", "Instamart": "Q2 FY27", "Zepto": "Q4 FY26"}, "text", "—",
     "Latest disclosed quarter per player. Zepto is private; its latest numbers are in the June 2026 UDRHP (IPO postponed Aug 2026)."); r += 1
arow(r, "days", "Days in period", {"Blinkit": 92, "Instamart": 92, "Zepto": 90}, "days", "Calendar",
     "Jul–Sep = 92 days; Jan–Mar 2026 = 90 days.", NUM0); r += 1
arow(r, "orders", "Orders in period", {"Blinkit": 398.9, "Instamart": 130.3, "Zepto": 210.01}, "mn", "Reported",
     "B02 HDFC Sec / Eternal Q2FY27 letter · I03 Swiggy Q2FY27 letter · Z01 Zepto UDRHP-I.", NUM2); r += 1
arow(r, "ov_total", "Order value in period", {"Blinkit": 20940, "Instamart": 9230, "Zepto": 8134}, "₹ Cr", "Reported",
     "B01 Blinkit NOV · I01 Instamart GOV · Zepto NRV Q4FY26 (Outlook Business, UDRHP). DIFFERENT BASES: NOV is after discounts; GOV before discounts; NRV ≈ GMV net of returns/cancellations.", NUM0); r += 1
arow(r, "ov_basis", "Order-value basis", {"Blinkit": "NOV", "Instamart": "GOV", "Zepto": "NRV"}, "text", "—",
     "This is why the model compares in ₹ per order, not % margins."); r += 1
arow(r, "stores_open", "Dark stores — start of period", {"Blinkit": 2443, "Instamart": 1171, "Zepto": 1065}, "#", "Reported",
     "B19 / I-series (Q1FY27 exit 1,171) / Zepto Q3FY26 exit 1,065 (Genvest, UDRHP).", NUM0); r += 1
arow(r, "stores_exit", "Dark stores — end of period", {"Blinkit": 2751, "Instamart": 1240, "Zepto": 1139}, "#", "Reported",
     "B07 · I08 · Z03.", NUM0); r += 1
arow(r, "nov_store_day", "NOV per store per day (Blinkit only)", {"Blinkit": 9.02}, "₹ lakh", "Reported",
     "B08 Eternal Q2FY27 letter. Used to derive Blinkit orders/store/day (Eternal does not report it directly).", NUM2); r += 1
arow(r, "opsd_rep", "Orders per store per day (reported)", {"Instamart": 1192, "Zepto": 2140}, "#", "Reported",
     "I09 Swiggy Q2FY27 letter (active store-days) · Z02 Zepto UDRHP-I.", NUM0); r += 1
arow(r, "area_total", "Total dark-store area (Instamart only)", {"Instamart": 5.21}, "mn sq ft", "Reported",
     "I10 Swiggy Q2FY27 letter. Used to derive average store size.", NUM2); r += 1

r += 1; section(A, r, "2. Monetisation & reported profit (reported)", 8); r += 1
arow(r, "blk_gp", "Blinkit gross profit", {"Blinkit": 5760}, "₹ Cr", "Reported",
     "B04 HDFC Sec table (INR 57,600 mn) = 27.5% of NOV. Inventory model: gross profit already includes ad income and customer fees, net of COGS and inventory losses (1.8% of NOV, B14).", NUM0); r += 1
arow(r, "im_rpo_prev", "Instamart adjusted revenue per order — prior quarter", {"Instamart": 108}, "₹", "Reported",
     "I14 Swiggy Q1FY27 letter (₹108 vs ₹97 in Q4FY26).", NUM0); r += 1
arow(r, "im_aov_prev", "Instamart AOV — prior quarter", {"Instamart": 691}, "₹", "Reported",
     "Swiggy Q2FY27 letter operating table (Q1FY27 AOV).", NUM0); r += 1
arow(r, "im_take_chg", "Instamart take-rate change in quarter", {"Instamart": -0.014}, "% of GOV", "Reported",
     "I11 Swiggy Q2FY27 CM bridge: take rate fell ~140 bps QoQ. Q2 revenue/order is DERIVED from this (Swiggy did not print it).", PCT); r += 1
arow(r, "contrib_cr", "Reported contribution (Blinkit)", {"Blinkit": 1118}, "₹ Cr", "Reported",
     "B05 HDFC Sec table (INR 11,180 mn) = 5.3% of NOV.", NUM0); r += 1
arow(r, "contrib_pct", "Reported contribution margin (Instamart)", {"Instamart": -0.010}, "% of GOV", "Reported",
     "I06 Swiggy Q2FY27: -1.0% of GOV. Swiggy CM includes delivery, fulfilment AND dark-store expenses (I18).", PCT); r += 1
arow(r, "ebitda_cr", "Reported adjusted EBITDA", {"Blinkit": 184, "Instamart": -895}, "₹ Cr", "Reported",
     "B06 Eternal Q2FY27 (0.9% of NOV) · I07 Swiggy Q2FY27 (-9.7% of GOV).", NUM0); r += 1
arow(r, "z_ebitda_po", "Zepto adjusted EBITDA per order", {"Zepto": -59.40}, "₹/order", "Reported (UDRHP)", "Z05.", NUM2); r += 1
arow(r, "z_total_cost", "Zepto total cost per order", {"Zepto": 127.79}, "₹/order", "Reported (UDRHP)",
     "Z06 — supply-chain, marketing, technology and corporate costs.", NUM2); r += 1
arow(r, "z_scvc", "Zepto supply-chain variable cost per order", {"Zepto": 61.24}, "₹/order", "Reported (UDRHP)", "Z07.", NUM2); r += 1
arow(r, "z_mkt", "Zepto digital marketing cost per order", {"Zepto": 1.01}, "₹/order", "Reported (UDRHP)", "Z09 (₹33.75 in FY25).", NUM2); r += 1
arow(r, "z_fixed", "Zepto fixed cost per order", {"Zepto": 52.34}, "₹/order", "Reported (UDRHP)",
     "Z08. NOTE: the three cost lines sum to ₹114.59 vs total ₹127.79 — the ₹13.20 gap is not explained in the summary tables; shown as 'residual'.", NUM2); r += 1

r += 1; section(A, r, "3. Order-level cost estimates (not disclosed by Blinkit/Instamart)", 8); r += 1
arow(r, "z_delivery", "Zepto average delivery cost per order", {"Zepto": 45.74}, "₹/order", "Reported (UDRHP)",
     "Z11 Zepto UDRHP-I (FY26; FY25 ₹45.80). The only public, audited QC delivery-cost-per-order figure.", NUM2); r += 1
arow(r, "delivery", "Last-mile delivery cost per order", {"Blinkit": f"=$E${r-1}", "Instamart": f"=$E${r-1}", "Zepto": f"=$E${r-1}"},
     "₹/order", "Estimate (proxy)",
     "Blinkit & Instamart don't disclose it → Zepto's audited figure used as a proxy for all three. Riders' base pay is ₹15–27/order before incentives (X04), so ₹46 all-in is plausible. KEY LEVER.",
     NUM2, estimate=True, key_lever=True); r += 1
arow(r, "other_var", "Other variable cost per order (picking, packaging, payments)",
     {"Blinkit": f"=$E${r}", "Instamart": f"=$E${r}", "Zepto": f"=E{ROW['z_scvc']}-E{ROW['z_delivery']}"},
     "₹/order", "Derived / proxy",
     "→ Zepto supply-chain variable cost (₹61.24) − delivery (₹45.74) = ₹15.50. Applied to all three.", NUM2, estimate=True); r += 1

r += 1; section(A, r, "4. Dark-store fixed-cost estimates (per store)", 8); r += 1
arow(r, "store_area", "Average store size",
     {"Blinkit": f"=$D${r}", "Instamart": f"=D{ROW['area_total']}*1000000/D{ROW['stores_exit']}", "Zepto": f"=$D${r}"},
     "sq ft", "Derived / proxy",
     "Instamart: 5.21 mn sq ft ÷ 1,240 stores = ~4,200 sq ft (derived). Industry range 3,000–8,000 sq ft (X02). Same size assumed for all.",
     NUM0, estimate=True); r += 1
arow(r, "rent", "Rent", {"Blinkit": 100, "Instamart": 100, "Zepto": 100}, "₹/sq ft/month", "Estimate",
     "Landlords quote ₹100–180 in NCR/Bengaluru and ₹70–110 in Chennai/Hyderabad/Pune (X01, Upstox). ₹100 = blended national network incl. smaller cities.",
     NUM0, estimate=True, key_lever=True); r += 1
arow(r, "fte", "Fixed store staff (manager, shift leads, inventory/receiving)", {"Blinkit": 10, "Instamart": 10, "Zepto": 10}, "FTE", "Estimate",
     "Analyst assumption — no public disclosure. Picking/packing labour is variable and sits in 'Other variable cost'.", NUM0, estimate=True); r += 1
arow(r, "fte_cost", "Loaded cost per FTE", {"Blinkit": 22000, "Instamart": 22000, "Zepto": 22000}, "₹/month", "Estimate",
     "Metro picker/packer wage ₹16–20k/month (X03); +~15–20% for PF/ESI/supervisor mix.", NUM0, estimate=True); r += 1
arow(r, "utilities", "Utilities, cold-chain power, security, maintenance", {"Blinkit": 120000, "Instamart": 120000, "Zepto": 120000},
     "₹/store/month", "Estimate", "Analyst assumption — no public disclosure. Tested in sensitivity.", NUM0, estimate=True); r += 1
arow(r, "capex", "Capex per new store (incl. warehousing share)", {"Blinkit": 2.5, "Instamart": 2.5, "Zepto": 2.5}, "₹ Cr", "Reported / proxy",
     "B10 Eternal Q1FY27 letter: ₹2.5 Cr steady-state (vs ₹1 Cr earlier). Applied to all three as a proxy.", NUM2, estimate=True); r += 1
arow(r, "res_fixed", "Share of residual cost that behaves like a FIXED store cost", {"Blinkit": 0, "Instamart": 0, "Zepto": 0}, "%", "Assumption",
     "Residual = reported order-level cost not explained by the lines above (see Calibration). 0% = treat all of it as variable (conservative for break-even).",
     PCT, key_lever=True); r += 1

r += 1; section(A, r, "5. Management targets (reported) — used to test management's own claims", 8); r += 1
arow(r, "ss_nov_day", "Steady-state NOV per store per day (Blinkit)", {"Blinkit": 11}, "₹ lakh", "Reported",
     "B12 Eternal Q1FY27 letter (vs ₹9.02 lakh today).", NUM2); r += 1
arow(r, "ss_margin", "Steady-state adj. EBITDA margin target (Blinkit)", {"Blinkit": 0.06}, "% of NOV", "Reported",
     "B11 Eternal Q1FY27 letter (EBIT 4%, pre-tax ROCE 41.7%).", PCT); r += 1
arow(r, "im_scale", "Scale multiple management says it needs (Instamart)", {"Instamart": 2.3}, "x", "Reported",
     "I12 Swiggy Q2FY27 letter: ~2.3x current scale (₹60,000 Cr annualised NOV vs ₹26,400 Cr).", NUM1); r += 1
arow(r, "im_target_cm", "Contribution per order management says it needs (Instamart)", {"Instamart": 30}, "₹/order", "Reported",
     "I12 Swiggy Q2FY27 letter.", NUM0); r += 1

r += 1; section(A, r, "6. Scenario levers — forward-looking changes vs today's calibrated base (12–18 month view)", 8); r += 1
SC_NAMES = ["Bear", "Base", "Bull"]
LEVERS = [
    ("opsd_pct", "Orders per store per day — change", PCT,
     {"Bear": -0.10, "Base": 0.0, "Bull": 0.15},
     {"Bear": "New-store dilution + share loss: Blinkit adds ~750 stores by Mar-27 (B15); new stores need 1–2 quarters to ramp (Swiggy Q2FY27 letter).",
      "Base": "Today's run-rate.",
      "Bull": "Instamart grew orders/store/day +9.5% in ONE quarter (I09); Blinkit steady-state target implies +22% (B12)."}),
    ("aov_pct", "Order value per order — change", PCT,
     {"Bear": 0.0, "Base": 0.0, "Bull": 0.05},
     {"Bear": "Flat baskets.", "Base": "Today.", "Bull": "Non-grocery mix; Instamart AOV +33% YoY in Q4FY26 (Swiggy press release). Take rate % held constant."}),
    ("nr_abs", "Net revenue per order — change (₹, monetisation)", RUPEE,
     {"Bear": -8.0, "Base": 0.0, "Bull": 10.0},
     {"Bear": "Price war: Instamart's take rate fell 140 bps in Q2FY27 (I11) = ~₹10/order on a ₹708 basket.",
      "Base": "Today.",
      "Bull": "Ads + private label + inventory model: Swiggy guides +80 bps (I13) = ~₹5.7/order; Zepto ads already ₹25.6/order (Z12)."}),
    ("deliv_abs", "Delivery cost per order — change (₹)", RUPEE,
     {"Bear": 5.0, "Base": 0.0, "Bull": -3.0},
     {"Bear": "Rider incentive escalation (festive/strike periods raised per-order payouts — Business Standard, Dec-2025).",
      "Base": "Today.", "Bull": "Batching + shorter distances as density rises (Zepto: distance 2.05→1.78 km FY24→FY26, Z-series)."}),
    ("rent_pct", "Rent per sq ft — change", PCT,
     {"Bear": 0.10, "Base": 0.0, "Bull": 0.0},
     {"Bear": "Dark-store rents up 15–20% in a year (X01).", "Base": "Today.", "Bull": "Flat."}),
    ("ovh_pct", "Central overhead per store — change", PCT,
     {"Bear": 0.05, "Base": 0.0, "Bull": -0.05},
     {"Bear": "More brand/marketing spend to defend share.", "Base": "Today.", "Bull": "Operating leverage on tech/corporate."}),
]
for s in SC_NAMES:
    for lev, label, fmt, vals, notes in LEVERS:
        v = vals[s]
        arow(r, f"sc_{s}_{lev}", f"{s}: {label}", {p: v for p in PLAYERS}, "change", "Scenario assumption", notes[s],
             fmt, key_lever=(s != "Base")); r += 1
r += 1
arow(r, "scenario", "SELECTED SCENARIO (drop-down: Bear / Base / Bull)", {"Blinkit": "Base"}, "text", "Selector",
     "Drives the 'Selected scenario' block on the Scenarios tab. Same scenario applies to all three players.", key_lever=True)
from openpyxl.worksheet.datavalidation import DataValidation
dv = DataValidation(type="list", formula1='"Bear,Base,Bull"', allow_blank=False)
A.add_data_validation(dv)
dv.add(f"C{r}")
A[f"D{r}"].value = None; A[f"E{r}"].value = None
r += 1
A.freeze_panes = "C5"

def ref(key, p, sheet="Assumptions"):
    return f"{sheet}!${PC[p]}${ROW[key]}"

# ---------------------------------------------------------------- Calibration
C = wb.create_sheet("Calibration")
C["A1"] = "CALIBRATION — rebuild each player's reported per-order economics, and size what our estimates don't explain"
C["A1"].font = Font(name=F, bold=True, size=12)
C["A2"] = ("Logic: net revenue per order and contribution/EBITDA per order are REPORTED (or derived from reported). Delivery, other-variable and store-fixed "
           "costs are ESTIMATES. Whatever reported cost the estimates don't explain becomes the 'residual', so the model reproduces the reported numbers exactly "
           "(check rows = 0). A large residual is a finding, not an error: it tells us how much cost sits outside the lines we can see.")
C["A2"].alignment = Alignment(wrap_text=True)
C["A2"].font = Font(name=F, italic=True)
C.merge_cells("A2:G2")
C.row_dimensions[2].height = 60
header(C, 4, ["ID", "₹ per order (unless stated)", "Blinkit", "Instamart", "Zepto", "How it's calculated", ""], [7, 50, 14, 14, 14, 90, 2])

CROW = {}
def crow(r, key, label, formulas, how, fmt=RUPEE, bold=False):
    CROW[key] = r
    C.cell(row=r, column=1, value=key).font = Font(name=F, color="808080", size=8)
    C.cell(row=r, column=2, value=label).font = BOLD if bold else BLACK
    for p in PLAYERS:
        f = formulas.get(p)
        c = C[f"{PC[p]}{r}"]
        if f is None:
            c.value, c.font = "n/a", Font(name=F, color="808080")
            c.alignment = Alignment(horizontal="center")
            continue
        c.value = f
        c.font = Font(name=F, bold=bold, color="008000" if "Assumptions!" in f and f.count("!") == 1 and f.startswith("=Assumptions!") else "000000")
        c.number_format = fmt
    h = C.cell(row=r, column=6, value=how)
    h.font, h.alignment = BLACK, Alignment(wrap_text=True)

def cr(key, p):
    return f"{PC[p]}{CROW[key]}"

r = 5
section(C, r, "A. Scale", 6); r += 1
crow(r, "aov", "Order value per order", {p: f"={ref('ov_total',p)}*10^7/({ref('orders',p)}*10^6)" for p in PLAYERS},
     "Order value (₹ Cr) ÷ orders. Blinkit = NOV basis, Instamart = GOV, Zepto = NRV."); r += 1
crow(r, "avg_stores", "Average stores in period", {p: f"=AVERAGE({ref('stores_open',p)},{ref('stores_exit',p)})" for p in PLAYERS},
     "Simple average of opening and closing store count.", NUM0); r += 1
crow(r, "opsd", "Orders per store per day",
     {"Blinkit": f"={ref('nov_store_day','Blinkit')}*10^5/{cr('aov','Blinkit')}",
      "Instamart": f"={ref('opsd_rep','Instamart')}", "Zepto": f"={ref('opsd_rep','Zepto')}"},
     "Blinkit: reported NOV/store/day (₹9.02 lakh) ÷ AOV (derived). Instamart & Zepto: reported.", NUM0); r += 1
crow(r, "opsd_chk", "Cross-check: orders ÷ avg stores ÷ days",
     {p: f"={ref('orders',p)}*10^6/{cr('avg_stores',p)}/{ref('days',p)}" for p in PLAYERS},
     "Sanity check only. Differs from reported because companies count active store-days (new stores open mid-quarter).", NUM0); r += 1

r += 1; section(C, r, "B. Monetisation (reported / derived)", 6); r += 1
crow(r, "net_rev", "Net revenue per order (gross profit / adjusted revenue)",
     {"Blinkit": f"={ref('blk_gp','Blinkit')}*10^7/({ref('orders','Blinkit')}*10^6)",
      "Instamart": f"=({ref('im_rpo_prev','Instamart')}/{ref('im_aov_prev','Instamart')}+{ref('im_take_chg','Instamart')})*{cr('aov','Instamart')}",
      "Zepto": f"={ref('z_ebitda_po','Zepto')}+{ref('z_total_cost','Zepto')}"},
     "Blinkit: reported gross profit ÷ orders. Instamart (DERIVED): prior-quarter take rate (₹108/₹691) minus the reported 140 bps drop, × this quarter's AOV. "
     "Zepto (DERIVED): EBITDA/order + total cost/order = gross profit/order.", bold=True); r += 1
crow(r, "net_rev_pct", "Net revenue as % of order value", {p: f"={cr('net_rev',p)}/{cr('aov',p)}" for p in PLAYERS},
     "Take rate on each player's own base — not comparable across players because the bases differ.", PCT); r += 1

r += 1; section(C, r, "C. Order-level costs", 6); r += 1
crow(r, "delivery", "Last-mile delivery", {p: f"={ref('delivery',p)}" for p in PLAYERS}, "Assumptions (Zepto reported; proxy for others)."); r += 1
crow(r, "other_var", "Other variable (picking, packaging, payments)", {p: f"={ref('other_var',p)}" for p in PLAYERS}, "Assumptions (derived from Zepto)."); r += 1
crow(r, "store_fixed_day", "Store fixed cost per store per day (₹)",
     {p: f"=({ref('store_area',p)}*{ref('rent',p)}+{ref('fte',p)}*{ref('fte_cost',p)}+{ref('utilities',p)})*12/365" for p in PLAYERS},
     "(store size × rent + fixed staff × loaded cost + utilities) per month × 12 ÷ 365.", RUPEE0); r += 1
crow(r, "store_fixed_po", "Store fixed cost per order", {p: f"={cr('store_fixed_day',p)}/{cr('opsd',p)}" for p in PLAYERS},
     "Store fixed cost per day ÷ orders per store per day. Falls as stores get busier — this is 'operating leverage'."); r += 1

r += 1; section(C, r, "D. Reported anchors", 6); r += 1
crow(r, "contrib_rep", "Reported contribution per order",
     {"Blinkit": f"={ref('contrib_cr','Blinkit')}*10^7/({ref('orders','Blinkit')}*10^6)",
      "Instamart": f"={ref('contrib_pct','Instamart')}*{cr('aov','Instamart')}", "Zepto": None},
     "Blinkit: ₹ Cr ÷ orders. Instamart: % of GOV × AOV. Zepto does not report a contribution line.", bold=True); r += 1
crow(r, "ebitda_rep", "Reported adjusted EBITDA per order",
     {"Blinkit": f"={ref('ebitda_cr','Blinkit')}*10^7/({ref('orders','Blinkit')}*10^6)",
      "Instamart": f"={ref('ebitda_cr','Instamart')}*10^7/({ref('orders','Instamart')}*10^6)",
      "Zepto": f"={ref('z_ebitda_po','Zepto')}"},
     "₹ Cr ÷ orders (Zepto reported per order).", bold=True); r += 1

r += 1; section(C, r, "E. Calibrated residual & central overhead", 6); r += 1
crow(r, "residual", "RESIDUAL order-level cost (not explained by estimates)",
     {"Blinkit": f"={cr('net_rev','Blinkit')}-{cr('delivery','Blinkit')}-{cr('other_var','Blinkit')}-{cr('store_fixed_po','Blinkit')}-{cr('contrib_rep','Blinkit')}",
      "Instamart": f"={cr('net_rev','Instamart')}-{cr('delivery','Instamart')}-{cr('other_var','Instamart')}-{cr('store_fixed_po','Instamart')}-{cr('contrib_rep','Instamart')}",
      "Zepto": f"={ref('z_total_cost','Zepto')}-{ref('z_scvc','Zepto')}-{ref('z_mkt','Zepto')}-{ref('z_fixed','Zepto')}"},
     "Blinkit/Instamart: net revenue − our estimated costs − reported contribution. Likely contents: mid-mile & mother-warehouse ops, customer support, "
     "new-store under-utilisation (Blinkit added 308 stores in Q2), surge/rain rider incentives above Zepto's average, retention spend. "
     "Zepto: the unexplained gap between its total cost/order and the three cost lines it lists.", bold=True); r += 1
crow(r, "residual_pct", "Residual as % of order value", {p: f"={cr('residual',p)}/{cr('aov',p)}" for p in PLAYERS}, "", PCT); r += 1
crow(r, "store_contrib", "Store contribution per order (model)",
     {p: f"={cr('net_rev',p)}-{cr('delivery',p)}-{cr('other_var',p)}-{cr('store_fixed_po',p)}-{cr('residual',p)}" for p in PLAYERS},
     "Net revenue − all order-level & store costs. Blinkit/Instamart reproduce reported contribution by construction. "
     "Zepto: comparable figure (Zepto's ₹52.34 'fixed cost' is split into our store-fixed estimate + central overhead).", bold=True); r += 1
crow(r, "overhead", "Central overhead per order (tech, corporate, brand marketing)",
     {"Blinkit": f"={cr('contrib_rep','Blinkit')}-{cr('ebitda_rep','Blinkit')}",
      "Instamart": f"={cr('contrib_rep','Instamart')}-{cr('ebitda_rep','Instamart')}",
      "Zepto": f"={ref('z_fixed','Zepto')}-{cr('store_fixed_po','Zepto')}+{ref('z_mkt','Zepto')}"},
     "Blinkit/Instamart: reported contribution − reported EBITDA. Zepto: its fixed cost/order minus our store-fixed estimate, plus marketing."); r += 1
crow(r, "overhead_day", "Central overhead per day, whole company (₹ Cr)",
     {p: f"={cr('overhead',p)}*{ref('orders',p)}*10^6/{ref('days',p)}/10^7" for p in PLAYERS},
     "Treated as FIXED in the break-even analysis: it doesn't grow 1-for-1 with orders.", NUM2); r += 1
crow(r, "ebitda_model", "Adjusted EBITDA per order (model)", {p: f"={cr('store_contrib',p)}-{cr('overhead',p)}" for p in PLAYERS},
     "Store contribution − central overhead.", bold=True); r += 1

r += 1; section(C, r, "F. Checks (must be 0.0)", 6); r += 1
crow(r, "chk_contrib", "Check: model contribution − reported",
     {"Blinkit": f"=ROUND({cr('store_contrib','Blinkit')}-{cr('contrib_rep','Blinkit')},6)",
      "Instamart": f"=ROUND({cr('store_contrib','Instamart')}-{cr('contrib_rep','Instamart')},6)", "Zepto": None}, "", NUM2); r += 1
crow(r, "chk_ebitda", "Check: model EBITDA − reported", {p: f"=ROUND({cr('ebitda_model',p)}-{cr('ebitda_rep',p)},6)" for p in PLAYERS}, "", NUM2); r += 1
crow(r, "chk_aov", "Check: derived AOV vs reported AOV (₹)",
     {"Blinkit": f"={cr('aov','Blinkit')}-525", "Instamart": f"={cr('aov','Instamart')}-708", "Zepto": f"={cr('aov','Zepto')}-387"},
     "Reported net AOV: Blinkit ₹525 (B03), Instamart ₹708 (I04), Zepto ₹387 (Pheonix Research / UDRHP). Small gaps = rounding in reported totals.", NUM1); r += 1
C.freeze_panes = "C5"

def cal(key, p):
    return f"Calibration!${PC[p]}${CROW[key]}"

def model_sheet(title, subtitle, how_width=80):
    ws = wb.create_sheet(title)
    ws["A1"] = title.upper()
    ws["A1"].font = Font(name=F, bold=True, size=12)
    ws["A2"] = subtitle
    ws["A2"].font = Font(name=F, italic=True)
    ws["A2"].alignment = Alignment(wrap_text=True)
    ws.merge_cells("A2:F2")
    ws.row_dimensions[2].height = 45
    header(ws, 4, ["ID", "Line", "Blinkit", "Instamart", "Zepto", "Formula logic"], [7, 52, 14, 14, 14, how_width])
    ws.freeze_panes = "C5"
    return ws

def mrow(ws, store, r, key, label, formulas, how, fmt=RUPEE, bold=False, top=False):
    store[key] = r
    ws.cell(row=r, column=1, value=key).font = Font(name=F, color="808080", size=8)
    ws.cell(row=r, column=2, value=label).font = BOLD if bold else BLACK
    for p in PLAYERS:
        f = formulas.get(p)
        c = ws[f"{PC[p]}{r}"]
        if f is None:
            c.value, c.font = "n/a", Font(name=F, color="808080")
            c.alignment = Alignment(horizontal="center")
            continue
        c.value = f
        pure_link = isinstance(f, str) and f.startswith("=") and "!" in f and not any(o in f[1:] for o in "+-*/(")
        c.font = Font(name=F, bold=bold, color="008000" if pure_link else "000000")
        c.number_format = fmt
        if top:
            c.border = Border(top=Side(style="thin"))
    h = ws.cell(row=r, column=6, value=how)
    h.font, h.alignment = BLACK, Alignment(wrap_text=True)

# ---------------------------------------------------------------- Per-Order P&L
PO = wb.create_sheet("Per-Order P&L")
PO["A1"] = "PER-ORDER P&L — what one order earns, ₹ and % of each player's own order value"
PO["A1"].font = Font(name=F, bold=True, size=12)
PO["A2"] = ("Compare players on the ₹ columns. The % columns use each player's own base (Blinkit NOV, Instamart GOV, Zepto NRV), "
            "so read them within a player, not across players.")
PO["A2"].font = Font(name=F, italic=True)
PO.merge_cells("A2:I2")
header(PO, 4, ["ID", "₹ per order", "Blinkit ₹", "Instamart ₹", "Zepto ₹", "Blinkit %", "Instamart %", "Zepto %", "Note"],
       [7, 46, 12, 12, 12, 11, 11, 11, 70])
PO.freeze_panes = "C5"
POR = {}
lines = [
    ("aov", "Order value per order", lambda p: f"={cal('aov',p)}", False, "Basis: NOV / GOV / NRV."),
    ("net_rev", "Net revenue per order", lambda p: f"={cal('net_rev',p)}", True, "Gross profit (Blinkit, Zepto) or adjusted revenue (Instamart) — what the platform keeps."),
    ("delivery", "  − Last-mile delivery", lambda p: f"=-{cal('delivery',p)}", False, "Estimate (Zepto audited figure as proxy)."),
    ("other_var", "  − Picking, packaging, payments", lambda p: f"=-{cal('other_var',p)}", False, "Derived from Zepto."),
    ("residual", "  − Residual order-level cost", lambda p: f"=-{cal('residual',p)}", False, "Calibrated: reported cost our estimates don't explain."),
    ("unit_cm", "→ Contribution before store fixed costs", None, True, "What each extra order adds to the store. Drives break-even."),
    ("store_fixed", "  − Store fixed cost (rent, staff, utilities)", lambda p: f"=-{cal('store_fixed_po',p)}", False, "At current orders/store/day."),
    ("store_contrib", "→ Store contribution", None, True, "≈ reported contribution (Blinkit, Instamart)."),
    ("overhead", "  − Central overhead", lambda p: f"=-{cal('overhead',p)}", False, "Tech, corporate, brand marketing."),
    ("ebitda", "→ Adjusted EBITDA per order", None, True, "→ reported (check on Calibration)."),
]
r = 5
for key, label, fn, bold, note in lines:
    POR[key] = r
    PO.cell(row=r, column=1, value=key).font = Font(name=F, color="808080", size=8)
    PO.cell(row=r, column=2, value=label).font = BOLD if bold else BLACK
    for i, p in enumerate(PLAYERS):
        col = PC[p]
        if fn:
            f = fn(p)
        elif key == "unit_cm":
            f = f"={col}{POR['net_rev']}+{col}{POR['delivery']}+{col}{POR['other_var']}+{col}{POR['residual']}"
        elif key == "store_contrib":
            f = f"={col}{POR['unit_cm']}+{col}{POR['store_fixed']}"
        else:
            f = f"={col}{POR['store_contrib']}+{col}{POR['overhead']}"
        c = PO[f"{col}{r}"]
        c.value, c.number_format = f, RUPEE
        c.font = Font(name=F, bold=bold, color="008000" if fn and f.count("!") == 1 and not f.startswith("=-") else "000000")
        pc = PO.cell(row=r, column=6 + i, value=f"={col}{r}/{col}${POR['aov'] if 'aov' in POR else r}")
        pc.number_format, pc.font = PCT, Font(name=F, bold=bold)
    PO.cell(row=r, column=9, value=note).font = BLACK
    r += 1

# ---------------------------------------------------------------- Store P&L
S = model_sheet("Store P&L", "One average dark store, per day and per month, at its current orders/store/day. "
                "Variable costs scale with orders; store fixed costs don't. Payback = capex ÷ monthly store contribution.")
SR = {}
r = 5
section(S, r, "Drivers", 6); r += 1
mrow(S, SR, r, "opsd", "Orders per store per day", {p: f"={cal('opsd',p)}" for p in PLAYERS}, "Calibration.", NUM0); r += 1
mrow(S, SR, r, "aov", "Order value per order", {p: f"={cal('aov',p)}" for p in PLAYERS}, "Calibration."); r += 1
mrow(S, SR, r, "nr_po", "Net revenue per order", {p: f"={cal('net_rev',p)}" for p in PLAYERS}, "Calibration."); r += 1
mrow(S, SR, r, "var_po", "Variable cost per order",
     {p: f"={cal('delivery',p)}+{cal('other_var',p)}+{cal('residual',p)}*(1-{ref('res_fixed',p)})" for p in PLAYERS},
     "Delivery + other variable + variable share of residual (Assumptions: residual fixed share)."); r += 1
mrow(S, SR, r, "fixed_day", "Store fixed cost per day",
     {p: f"={cal('store_fixed_day',p)}+{cal('residual',p)}*{ref('res_fixed',p)}*{cal('opsd',p)}" for p in PLAYERS},
     "Rent + staff + utilities, plus any residual treated as fixed (held at today's ₹/day).", RUPEE0); r += 1
mrow(S, SR, r, "ovh_day", "Allocated central overhead per store per day",
     {p: f"={cal('overhead',p)}*{PC[p]}{SR['opsd']}" for p in PLAYERS},
     "Central overhead per order × orders per store per day (≈ company overhead per day ÷ stores). Allocation only — closing one store would not save this.", RUPEE0); r += 1
r += 1; section(S, r, "Daily P&L (₹)", 6); r += 1
mrow(S, SR, r, "d_ov", "Order value", {p: f"={PC[p]}{SR['opsd']}*{PC[p]}{SR['aov']}" for p in PLAYERS}, "Orders × order value.", RUPEE0); r += 1
mrow(S, SR, r, "d_nr", "Net revenue", {p: f"={PC[p]}{SR['opsd']}*{PC[p]}{SR['nr_po']}" for p in PLAYERS}, "Orders × net revenue per order.", RUPEE0); r += 1
mrow(S, SR, r, "d_var", "− Variable costs", {p: f"=-{PC[p]}{SR['opsd']}*{PC[p]}{SR['var_po']}" for p in PLAYERS}, "", RUPEE0); r += 1
mrow(S, SR, r, "d_fixed", "− Store fixed costs", {p: f"=-{PC[p]}{SR['fixed_day']}" for p in PLAYERS}, "", RUPEE0); r += 1
mrow(S, SR, r, "d_sc", "→ Store contribution per day", {p: f"=SUM({PC[p]}{SR['d_nr']}:{PC[p]}{SR['d_fixed']})" for p in PLAYERS}, "", RUPEE0, bold=True, top=True); r += 1
mrow(S, SR, r, "d_ovh", "− Allocated central overhead", {p: f"=-{PC[p]}{SR['ovh_day']}" for p in PLAYERS}, "", RUPEE0); r += 1
mrow(S, SR, r, "d_eb", "→ Fully-loaded EBITDA per store per day", {p: f"={PC[p]}{SR['d_sc']}+{PC[p]}{SR['d_ovh']}" for p in PLAYERS}, "", RUPEE0, bold=True, top=True); r += 1
r += 1; section(S, r, "Monthly & payback", 6); r += 1
mrow(S, SR, r, "m_sc", "Store contribution per month (₹ lakh)", {p: f"={PC[p]}{SR['d_sc']}*365/12/10^5" for p in PLAYERS}, "Daily × 365/12.", NUM2); r += 1
mrow(S, SR, r, "m_eb", "Fully-loaded EBITDA per store per month (₹ lakh)", {p: f"={PC[p]}{SR['d_eb']}*365/12/10^5" for p in PLAYERS}, "", NUM2); r += 1
mrow(S, SR, r, "m_margin", "Store contribution margin (% of order value)", {p: f"={PC[p]}{SR['d_sc']}/{PC[p]}{SR['d_ov']}" for p in PLAYERS}, "", PCT); r += 1
mrow(S, SR, r, "payback", "Store-level payback (before head-office costs) on ₹2.5 Cr capex, months",
     {p: f'=IF({PC[p]}{SR["m_sc"]}>0,{ref("capex",p)}*100/{PC[p]}{SR["m_sc"]},"Never at this density")' for p in PLAYERS},
     "Capex (₹ Cr ×100 = ₹ lakh) ÷ monthly store contribution: the cash a store adds BEFORE head-office costs. Use for open/close decisions.", NUM1, bold=True); r += 1
mrow(S, SR, r, "payback_full", "Fully-loaded payback (after allocated head-office costs) on ₹2.5 Cr capex, months",
     {p: f'=IF({PC[p]}{SR["m_eb"]}>0,{ref("capex",p)}*100/{PC[p]}{SR["m_eb"]},"Never at this density")' for p in PLAYERS},
     "Capex ÷ monthly fully-loaded EBITDA per store. Use for whether the network as a whole earns back its capex.", NUM1, bold=True); r += 1

# ---------------------------------------------------------------- Break-even
BE = model_sheet("Break-even", "How busy does a store need to be? Two thresholds: (1) store break-even — the store covers its own rent, staff "
                 "and utilities; (2) fully-loaded break-even — it also covers its share of head-office overhead. Plus tests of management's own targets.")
BR = {}
r = 5
section(BE, r, "Order-density break-even", 6); r += 1
mrow(BE, BR, r, "unit_cm", "Contribution per order before store fixed costs", {p: f"='Store P&L'!{PC[p]}{SR['nr_po']}-'Store P&L'!{PC[p]}{SR['var_po']}" for p in PLAYERS},
     "Net revenue − variable cost per order. If ≤ 0, no amount of volume breaks even.", bold=True); r += 1
mrow(BE, BR, r, "fixed_day", "Store fixed cost per day", {p: f"='Store P&L'!{PC[p]}{SR['fixed_day']}" for p in PLAYERS}, "", RUPEE0); r += 1
mrow(BE, BR, r, "ovh_day", "Allocated overhead per store per day", {p: f"='Store P&L'!{PC[p]}{SR['ovh_day']}" for p in PLAYERS}, "", RUPEE0); r += 1
mrow(BE, BR, r, "be_store", "Break-even orders/store/day — STORE level",
     {p: f'=IF({PC[p]}{BR["unit_cm"]}>0,{PC[p]}{BR["fixed_day"]}/{PC[p]}{BR["unit_cm"]},"Not reachable")' for p in PLAYERS},
     "Fixed cost per day ÷ contribution per order.", NUM0, bold=True); r += 1
mrow(BE, BR, r, "be_full", "Break-even orders/store/day — FULLY LOADED",
     {p: f'=IF({PC[p]}{BR["unit_cm"]}>0,({PC[p]}{BR["fixed_day"]}+{PC[p]}{BR["ovh_day"]})/{PC[p]}{BR["unit_cm"]},"Not reachable")' for p in PLAYERS},
     "(Store fixed + allocated overhead) ÷ contribution per order. Holds overhead per store constant — i.e. overhead grows with the network.", NUM0, bold=True); r += 1
mrow(BE, BR, r, "current", "Current orders/store/day", {p: f"='Store P&L'!{PC[p]}{SR['opsd']}" for p in PLAYERS}, "", NUM0); r += 1
mrow(BE, BR, r, "headroom", "Current vs fully-loaded break-even",
     {p: f'=IF(ISNUMBER({PC[p]}{BR["be_full"]}),{PC[p]}{BR["current"]}/{PC[p]}{BR["be_full"]}-1,"n/a")' for p in PLAYERS},
     "+ = above break-even; − = how far short.", PCT); r += 1

r += 1; section(BE, r, "Monetisation break-even at today's density", 6); r += 1
mrow(BE, BR, r, "be_nr", "Net revenue per order needed for EBITDA = 0",
     {p: f"='Store P&L'!{PC[p]}{SR['var_po']}+({PC[p]}{BR['fixed_day']}+{PC[p]}{BR['ovh_day']})/{PC[p]}{BR['current']}" for p in PLAYERS},
     "Variable cost + (fixed + overhead per day) ÷ current orders.", bold=True); r += 1
mrow(BE, BR, r, "nr_gap", "Gap vs today's net revenue per order", {p: f"={PC[p]}{BR['be_nr']}-'Store P&L'!{PC[p]}{SR['nr_po']}" for p in PLAYERS},
     "₹ per order of extra monetisation (ads, private label, fees) OR cost cuts needed.", RUPEE); r += 1
mrow(BE, BR, r, "be_aov", "…equivalent order value at today's take rate",
     {p: f"={PC[p]}{BR['be_nr']}/({cal('net_rev',p)}/{cal('aov',p)})" for p in PLAYERS},
     "Assumes take rate % and cost per order stay constant as baskets grow (optimistic: bigger baskets cost a bit more to pick and carry).", RUPEE0); r += 1

r += 1; section(BE, r, "Test management's own targets", 6); r += 1
mrow(BE, BR, r, "ss_opsd", "Blinkit: orders/store/day at ₹11 lakh NOV/day target",
     {"Blinkit": f"={ref('ss_nov_day','Blinkit')}*10^5/{cal('aov','Blinkit')}"}, "Target NOV/day ÷ AOV.", NUM0); r += 1
mrow(BE, BR, r, "ss_margin_model", "Blinkit: model EBITDA margin at that density (today's unit economics)",
     {"Blinkit": f"=({PC['Blinkit']}{BR['unit_cm']}*{PC['Blinkit']}{BR['ss_opsd']}-{PC['Blinkit']}{BR['fixed_day']}-{PC['Blinkit']}{BR['ovh_day']})/({PC['Blinkit']}{BR['ss_opsd']}*{cal('aov','Blinkit')})"},
     "Density gain only — same ₹ per order economics and same overhead per store.", PCT, bold=True); r += 1
mrow(BE, BR, r, "ss_target", "Blinkit: management's steady-state target", {"Blinkit": f"={ref('ss_margin','Blinkit')}"}, "", PCT); r += 1
mrow(BE, BR, r, "ss_gap", "Blinkit: ₹/order still needed from monetisation or cost to hit target",
     {"Blinkit": f"=({PC['Blinkit']}{BR['ss_target']}-{PC['Blinkit']}{BR['ss_margin_model']})*{cal('aov','Blinkit')}"},
     "What density alone does NOT deliver.", RUPEE, bold=True); r += 1
mrow(BE, BR, r, "im_ovh_scaled", "Instamart: overhead per order at 2.3x scale",
     {"Instamart": f"={cal('overhead','Instamart')}/{ref('im_scale','Instamart')}"}, "Overhead treated as fixed in ₹/day → per order falls with scale.", RUPEE); r += 1
mrow(BE, BR, r, "im_ebitda_target", "Instamart: EBITDA/order at 2.3x scale AND ₹30 contribution",
     {"Instamart": f"={ref('im_target_cm','Instamart')}-{PC['Instamart']}{BR['im_ovh_scaled']}"}, "Positive = management's arithmetic holds.", RUPEE, bold=True); r += 1
mrow(BE, BR, r, "im_ebitda_scale_only", "Instamart: EBITDA/order at 2.3x scale with TODAY's contribution",
     {"Instamart": f"={cal('contrib_rep','Instamart')}-{PC['Instamart']}{BR['im_ovh_scaled']}"}, "Shows scale alone isn't enough.", RUPEE, bold=True); r += 1
mrow(BE, BR, r, "im_cm_gap", "Instamart: contribution improvement needed (₹/order)",
     {"Instamart": f"={ref('im_target_cm','Instamart')}-{cal('contrib_rep','Instamart')}"}, "From −₹7 to +₹30.", RUPEE); r += 1

# ---------------------------------------------------------------- Scenarios
SCN = wb.create_sheet("Scenarios")
SCN["A1"] = "SCENARIOS — Bear / Base / Bull for each player (levers on Assumptions §6)"
SCN["A1"].font = Font(name=F, bold=True, size=12)
SCN["A2"] = ("Base = today's calibrated economics. Bear = price war + new-store dilution. Bull = density + monetisation gains. "
             "Change the levers on Assumptions §6, or the drop-down there to switch the 'Selected scenario' block at the bottom.")
SCN["A2"].font = Font(name=F, italic=True)
SCN.merge_cells("A2:K2")
SCN.column_dimensions["A"].width = 7
SCN.column_dimensions["B"].width = 46
SCOL = {}
col = 3
for p in PLAYERS:
    SCN.merge_cells(start_row=4, start_column=col, end_row=4, end_column=col + 2)
    c = SCN.cell(row=4, column=col, value=p)
    c.font, c.fill, c.alignment = HDR, HDR_FILL, Alignment(horizontal="center")
    for i, s in enumerate(SC_NAMES):
        letter = get_column_letter(col + i)
        SCOL[(p, s)] = letter
        h = SCN.cell(row=5, column=col + i, value=s)
        h.font, h.fill, h.alignment = BOLD, SEC_FILL, Alignment(horizontal="center")
        SCN.column_dimensions[letter].width = 12
    col += 3
SCN.cell(row=5, column=2, value="₹ unless stated").font = BOLD
SCN.freeze_panes = "C6"
SRW = {}

def srow(r, key, label, fn, fmt=RUPEE, bold=False):
    SRW[key] = r
    SCN.cell(row=r, column=1, value=key).font = Font(name=F, color="808080", size=8)
    SCN.cell(row=r, column=2, value=label).font = BOLD if bold else BLACK
    for p in PLAYERS:
        for s in SC_NAMES:
            c = SCN[f"{SCOL[(p, s)]}{r}"]
            c.value, c.number_format = fn(p, s, SCOL[(p, s)]), fmt
            c.font = Font(name=F, bold=bold)

def lv(s, lev, p):
    return ref(f"sc_{s}_{lev}", p)

r = 6
srow(r, "opsd", "Orders per store per day", lambda p, s, c: f"={cal('opsd',p)}*(1+{lv(s,'opsd_pct',p)})", NUM0); r += 1
srow(r, "aov", "Order value per order", lambda p, s, c: f"={cal('aov',p)}*(1+{lv(s,'aov_pct',p)})"); r += 1
srow(r, "nr", "Net revenue per order", lambda p, s, c: f"={cal('net_rev',p)}*(1+{lv(s,'aov_pct',p)})+{lv(s,'nr_abs',p)}",
     bold=True); r += 1
srow(r, "var", "Variable cost per order",
     lambda p, s, c: f"={cal('delivery',p)}+{lv(s,'deliv_abs',p)}+{cal('other_var',p)}+{cal('residual',p)}*(1-{ref('res_fixed',p)})"); r += 1
srow(r, "unit", "Contribution per order before store fixed", lambda p, s, c: f"={c}{SRW['nr']}-{c}{SRW['var']}", bold=True); r += 1
srow(r, "fixed", "Store fixed cost per day",
     lambda p, s, c: f"=({ref('store_area',p)}*{ref('rent',p)}*(1+{lv(s,'rent_pct',p)})+{ref('fte',p)}*{ref('fte_cost',p)}+{ref('utilities',p)})*12/365"
                     f"+{cal('residual',p)}*{ref('res_fixed',p)}*{cal('opsd',p)}", RUPEE0); r += 1
srow(r, "ovh", "Allocated overhead per store per day",
     lambda p, s, c: f"='Store P&L'!{PC[p]}{SR['ovh_day']}*(1+{lv(s,'ovh_pct',p)})", RUPEE0); r += 1
srow(r, "sc_day", "Store contribution per day", lambda p, s, c: f"={c}{SRW['opsd']}*{c}{SRW['unit']}-{c}{SRW['fixed']}", RUPEE0, bold=True); r += 1
srow(r, "eb_day", "Fully-loaded EBITDA per store per day", lambda p, s, c: f"={c}{SRW['sc_day']}-{c}{SRW['ovh']}", RUPEE0, bold=True); r += 1
srow(r, "eb_po", "Adj. EBITDA per order", lambda p, s, c: f"={c}{SRW['eb_day']}/{c}{SRW['opsd']}", bold=True); r += 1
srow(r, "eb_m", "Adj. EBITDA margin (% of own order value)", lambda p, s, c: f"={c}{SRW['eb_day']}/({c}{SRW['opsd']}*{c}{SRW['aov']})", PCT, bold=True); r += 1
srow(r, "be_store", "Break-even orders/day — store level",
     lambda p, s, c: f'=IF({c}{SRW["unit"]}>0,IF({c}{SRW["fixed"]}/{c}{SRW["unit"]}>10000,">10k: unrealistic",{c}{SRW["fixed"]}/{c}{SRW["unit"]}),"Not reachable")', NUM0); r += 1
srow(r, "be_full", "Break-even orders/day — fully loaded",
     lambda p, s, c: f'=IF({c}{SRW["unit"]}>0,IF(({c}{SRW["fixed"]}+{c}{SRW["ovh"]})/{c}{SRW["unit"]}>10000,">10k: unrealistic",({c}{SRW["fixed"]}+{c}{SRW["ovh"]})/{c}{SRW["unit"]}),"Not reachable")', NUM0); r += 1
srow(r, "payback", "Store-level payback, before head-office costs (months)",
     lambda p, s, c: f'=IF({c}{SRW["sc_day"]}>0,IF({ref("capex",p)}*10^7/({c}{SRW["sc_day"]}*365/12)>120,">10 years",{ref("capex",p)}*10^7/({c}{SRW["sc_day"]}*365/12)),"Never")', NUM1, bold=True); r += 1
srow(r, "payback_full", "Fully-loaded payback, after head-office costs (months)",
     lambda p, s, c: f'=IF({c}{SRW["eb_day"]}>0,IF({ref("capex",p)}*10^7/({c}{SRW["eb_day"]}*365/12)>240,">20 years",{ref("capex",p)}*10^7/({c}{SRW["eb_day"]}*365/12)),"Never")', NUM1, bold=True); r += 1
srow(r, "eb_q", "Company adj. EBITDA, quarterly run-rate (₹ Cr)",
     lambda p, s, c: f"={c}{SRW['eb_po']}*{ref('orders',p)}*10^6*(1+{lv(s,'opsd_pct',p)})/10^7", NUM0, bold=True); r += 1
SCN.cell(row=r, column=2, value="Company run-rate = EBITDA/order × this quarter's orders, scaled for the density change (store count held). Check: Base column = reported adj. EBITDA (₹184 Cr / −₹895 Cr / Zepto −₹1,248 Cr).").font = Font(name=F, italic=True, size=9)
r += 2

section(SCN, r, "Selected scenario (from Assumptions drop-down)", 5); r += 1
sel = ref("scenario", "Blinkit")
SCN.cell(row=r, column=2, value="Selected:").font = BOLD
SCN.cell(row=r, column=3, value=f"={sel}").font = Font(name=F, bold=True, color="008000")
r += 1
for i, p in enumerate(PLAYERS):
    h = SCN.cell(row=r, column=3 + i, value=p)
    h.font, h.fill = HDR, HDR_FILL
r += 1
for key, label, fmt in [("eb_po", "Adj. EBITDA per order", RUPEE), ("eb_m", "Adj. EBITDA margin", PCT),
                        ("be_full", "Break-even orders/day — fully loaded", NUM0), ("payback", "Store-level payback, before head-office costs (months)", NUM1),
                        ("payback_full", "Fully-loaded payback, after head-office costs (months)", NUM1),
                        ("eb_q", "Company adj. EBITDA, quarterly (₹ Cr)", NUM0)]:
    SCN.cell(row=r, column=2, value=label).font = BLACK
    for i, p in enumerate(PLAYERS):
        first, last = SCOL[(p, "Bear")], SCOL[(p, "Bull")]
        c = SCN.cell(row=r, column=3 + i,
                     value=f"=INDEX({first}{SRW[key]}:{last}{SRW[key]},MATCH({sel},{first}$5:{last}$5,0))")
        c.number_format = fmt
        c.font = BOLD
    r += 1

# ---------------------------------------------------------------- Sensitivity
SE = wb.create_sheet("Sensitivity")
SE["A1"] = "SENSITIVITY — which numbers matter most? (live formulas, base = today's calibrated economics)"
SE["A1"].font = Font(name=F, bold=True, size=12)
SE["A2"] = ("Table 1: adj. EBITDA per order (₹) by orders/store/day × basket size. Table 2: store-level break-even orders/day by delivery-cost change × "
            "monetisation change. Table 3: lever ranking — ₹/order EBITDA gain from a 10% improvement in each lever. Green = profitable / reachable.")
SE["A2"].font = Font(name=F, italic=True)
SE["A2"].alignment = Alignment(wrap_text=True)
SE.merge_cells("A2:I2")
SE.row_dimensions[2].height = 40
SE.column_dimensions["A"].width = 3
SE.column_dimensions["B"].width = 30
for ci in range(3, 11):
    SE.column_dimensions[get_column_letter(ci)].width = 12
from openpyxl.formatting.rule import CellIsRule
GOOD = PatternFill("solid", fgColor="C6EFCE")
BAD = PatternFill("solid", fgColor="FFC7CE")

def sp(key, p):  # Store P&L cell
    return f"'Store P&L'!${PC[p]}${SR[key]}"

OPSD_GRID = [800, 1000, 1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600]
AOV_GRID = [-0.10, -0.05, 0.0, 0.05, 0.10, 0.15]
DEL_GRID = [-10, -5, 0, 5, 10, 15]
NR_GRID = [-10, -5, 0, 5, 10, 15, 20]
r = 4
for p in PLAYERS:
    SE.cell(row=r, column=2, value=f"Table 1 — {p}: adj. EBITDA per order (₹)").font = Font(name=F, bold=True, size=11)
    r += 1
    SE.cell(row=r, column=2, value="Orders/store/day ↓  ·  Basket size change →").font = BOLD
    for j, a in enumerate(AOV_GRID):
        c = SE.cell(row=r, column=3 + j, value=a)
        c.font, c.number_format, c.fill = Font(name=F, bold=True, color="0000FF"), '+0%;-0%;0%', SEC_FILL
    hdr_row = r
    r += 1
    top = r
    for x in OPSD_GRID:
        c = SE.cell(row=r, column=2, value=x)
        c.font, c.number_format, c.fill = Font(name=F, bold=True, color="0000FF"), NUM0, SEC_FILL
        for j in range(len(AOV_GRID)):
            colL = get_column_letter(3 + j)
            f = (f"=($B{r}*({sp('nr_po',p)}*(1+{colL}${hdr_row})-{sp('var_po',p)})-{sp('fixed_day',p)}-{sp('ovh_day',p)})/$B{r}")
            cell = SE.cell(row=r, column=3 + j, value=f)
            cell.number_format, cell.font = RUPEE, BLACK
        r += 1
    rng = f"C{top}:{get_column_letter(2 + len(AOV_GRID))}{r-1}"
    SE.conditional_formatting.add(rng, CellIsRule(operator="greaterThan", formula=["0"], fill=GOOD))
    SE.conditional_formatting.add(rng, CellIsRule(operator="lessThanOrEqual", formula=["0"], fill=BAD))
    SE.cell(row=r, column=2, value=f"Today: ").font = Font(name=F, italic=True, size=9)
    t = SE.cell(row=r, column=3, value=f"={sp('opsd',p)}")
    t.number_format, t.font = NUM0, Font(name=F, italic=True, size=9, color="008000")
    SE.cell(row=r, column=4, value="orders/day at base basket. Basket change scales net revenue at today's take rate; cost per order held flat.").font = Font(name=F, italic=True, size=9)
    r += 2

for p in PLAYERS:
    SE.cell(row=r, column=2, value=f"Table 2 — {p}: store-level break-even orders/day").font = Font(name=F, bold=True, size=11)
    r += 1
    SE.cell(row=r, column=2, value="Delivery Δ ₹/order ↓  ·  Net revenue Δ ₹/order →").font = BOLD
    for j, n in enumerate(NR_GRID):
        c = SE.cell(row=r, column=3 + j, value=n)
        c.font, c.number_format, c.fill = Font(name=F, bold=True, color="0000FF"), '+"₹"0;-"₹"0;"₹"0', SEC_FILL
    hdr_row = r
    r += 1
    top = r
    for d in DEL_GRID:
        c = SE.cell(row=r, column=2, value=d)
        c.font, c.number_format, c.fill = Font(name=F, bold=True, color="0000FF"), '+"₹"0;-"₹"0;"₹"0', SEC_FILL
        for j in range(len(NR_GRID)):
            colL = get_column_letter(3 + j)
            unit = f"({sp('nr_po',p)}+{colL}${hdr_row}-{sp('var_po',p)}-$B{r})"
            cell = SE.cell(row=r, column=3 + j, value=f'=IF({unit}>0,{sp("fixed_day",p)}/{unit},"n/r")')
            cell.number_format, cell.font = NUM0, BLACK
        r += 1
    rng = f"C{top}:{get_column_letter(2 + len(NR_GRID))}{r-1}"
    SE.conditional_formatting.add(rng, CellIsRule(operator="lessThanOrEqual", formula=[sp("opsd", p)], fill=GOOD))
    SE.cell(row=r, column=2, value="Green = break-even at or below today's orders/day. n/r = not reachable (each order loses money).").font = Font(name=F, italic=True, size=9)
    r += 2

SE.cell(row=r, column=2, value="Table 3 — Lever ranking: ₹/order EBITDA gain from a 10% improvement").font = Font(name=F, bold=True, size=11)
r += 1
for i, h in enumerate(["Lever", "Blinkit", "Instamart", "Zepto", "Rank B", "Rank I", "Rank Z"]):
    c = SE.cell(row=r, column=2 + i, value=h)
    c.font, c.fill = HDR, HDR_FILL
r += 1
LEV_SHOCK = 0.10
SE.cell(row=r - 2, column=7, value=LEV_SHOCK).font = BLUE
SE.cell(row=r - 2, column=7).number_format = PCT
SE.cell(row=r - 2, column=8, value="← shock size (edit)").font = Font(name=F, italic=True, size=9)
shock = f"$G${r-2}"
lev_rows = [
    ("Orders/store/day +10%", lambda p: f"=({sp('fixed_day',p)}+{sp('ovh_day',p)})/{sp('opsd',p)}-({sp('fixed_day',p)}+{sp('ovh_day',p)})/({sp('opsd',p)}*(1+{shock}))"),
    ("Net revenue per order +10%", lambda p: f"={sp('nr_po',p)}*{shock}"),
    ("Delivery cost −10%", lambda p: f"={cal('delivery',p)}*{shock}"),
    ("Rent −10%", lambda p: f"={ref('store_area',p)}*{ref('rent',p)}*12/365*{shock}/{sp('opsd',p)}"),
    ("Central overhead −10%", lambda p: f"={sp('ovh_day',p)}*{shock}/{sp('opsd',p)}"),
    ("Residual cost −10%", lambda p: f"={cal('residual',p)}*{shock}"),
]
lt = r
LEV_TOP = r
for label, fn in lev_rows:
    SE.cell(row=r, column=2, value=label).font = BLACK
    for i, p in enumerate(PLAYERS):
        c = SE.cell(row=r, column=3 + i, value=fn(p))
        c.number_format, c.font = RUPEE, BLACK
    r += 1
lb = r - 1
for rr in range(lt, lb + 1):
    for i in range(3):
        colL = get_column_letter(3 + i)
        c = SE.cell(row=rr, column=6 + i, value=f"=RANK({colL}{rr},{colL}${lt}:{colL}${lb})")
        c.number_format, c.font = "0", BOLD
SE.cell(row=r, column=2, value="Rank 1 = the lever worth pulling first. Note 10% of net revenue is a bigger ₹ move for Blinkit (₹144 base) than Zepto (₹68).").font = Font(name=F, italic=True, size=9)
r += 2
SE.cell(row=r, column=2, value="Table 4 — Zepto: does the ₹13.20 unexplained cost change the STORE-LEVEL verdict?").font = Font(name=F, bold=True, size=11)
r += 1
for i, h in enumerate(["Share of ₹13.20 treated as a FIXED STORE cost (₹/day held at today's level)", "Contribution per order", "Store-level break-even orders/day"]):
    c = SE.cell(row=r, column=2 + i, value=h)
    c.font, c.fill = HDR, HDR_FILL
r += 1
for share in [0, 0.5, 1.0]:
    c = SE.cell(row=r, column=2, value=share)
    c.font, c.number_format = BLUE, PCT
    u = SE.cell(row=r, column=3, value=f"={cal('net_rev','Zepto')}-{cal('delivery','Zepto')}-{cal('other_var','Zepto')}-{cal('residual','Zepto')}*(1-B{r})")
    u.number_format = RUPEE
    b = SE.cell(row=r, column=4, value=f'=IF(C{r}>0,({cal("store_fixed_day","Zepto")}+{cal("residual","Zepto")}*B{r}*{cal("opsd","Zepto")})/C{r},"Not reachable")')
    b.number_format = NUM0
    r += 1
c = SE.cell(row=r, column=2, value="All of it is head-office overhead (outside the store)")
c.font = BLACK
u = SE.cell(row=r, column=3, value=f"={cal('net_rev','Zepto')}-{cal('delivery','Zepto')}-{cal('other_var','Zepto')}")
u.number_format = RUPEE
b = SE.cell(row=r, column=4, value=f'=IF(C{r}>0,{cal("store_fixed_day","Zepto")}/C{r},"Not reachable")')
b.number_format = NUM0
r += 1
SE.cell(row=r, column=2, value="All rows are STORE-LEVEL break-even (store covers its own costs, before head-office). Today Zepto runs 2,140 orders/store/day — every case is above that.").font = Font(name=F, italic=True, size=9)

# ---------------------------------------------------------------- Trend
from openpyxl.chart import LineChart, Reference
T = wb.create_sheet("Trend")
T["A1"] = "TREND — reported history (inputs in blue, ratios are formulas; sources on Sources tab B16, B17, I15–I17)"
T["A1"].font = Font(name=F, bold=True, size=12)
T["A2"] = "Historical reported series — kept here rather than on Assumptions because they describe the past and do not drive the model."
T["A2"].font = Font(name=F, italic=True)
qs = ["Q1FY25", "Q2FY25", "Q3FY25", "Q4FY25", "Q1FY26", "Q2FY26", "Q3FY26", "Q4FY26", "Q1FY27", "Q2FY27"]
blk_eb_cr = [-3, -8, -103, -178, -162, -156, 4, 37, 102, 184]   # ₹ Cr, Eternal letters (verified vs press, see Sources B16)
blk_nov = [4061, 4928, 6020, 7362, 9203, 11679, 13300, 14386, 17132, 20940]
im_cm = [None, None, None, -0.056, -0.046, -0.026, -0.0245, -0.018, -0.002, -0.010]
im_gov = [None, None, None, None, None, 7022, 7938, 7881, 7907, 9230]
im_eb = [None, None, None, None, None, -849, -908, -858, -778, -895]
im_opsd = [None, None, None, None, None, 1025, 1034, 1093, 1089, 1192]
heads = ["Quarter", "Blinkit NOV (₹ Cr)", "Blinkit adj. EBITDA (₹ Cr)", "Blinkit adj. EBITDA (% NOV)", "Instamart CM (% GOV)",
         "Instamart GOV (₹ Cr)", "Instamart adj. EBITDA (₹ Cr)", "Instamart adj. EBITDA (% GOV)", "Instamart orders/store/day"]
header(T, 4, heads, [10, 16, 18, 18, 18, 16, 18, 18, 18])
for i, q in enumerate(qs):
    rr = 5 + i
    T.cell(row=rr, column=1, value=q).font = BLACK
    for ci, (series, fmt) in {2: (blk_nov, NUM0), 3: (blk_eb_cr, NUM0), 5: (im_cm, PCT), 6: (im_gov, NUM0), 7: (im_eb, NUM0)}.items():
        v = series[i]
        c = T.cell(row=rr, column=ci, value=v)
        c.font, c.number_format = BLUE, fmt
    m = T.cell(row=rr, column=4, value=f"=C{rr}/B{rr}")
    m.number_format = PCT
    if im_gov[i] is not None:
        g = T.cell(row=rr, column=8, value=f"=G{rr}/F{rr}")
        g.number_format = PCT
    o = T.cell(row=rr, column=9, value=im_opsd[i])
    o.font, o.number_format = BLUE, NUM0
T["A16"] = ("Notes: Blinkit adj. EBITDA is entered in ₹ Cr and divided by NOV here — broker tables print Q1FY25–Q2FY26 margins as % of REVENUE "
            "(e.g. Q4FY25 −₹178 Cr = −10.4% of revenue but −2.4% of NOV), which is not comparable after the Q2FY26 inventory-model switch. "
            "Instamart Q3FY26 CM derived (+65 bps QoQ to −1.8%); Q1FY27 = −0.2% (one press report says +0.2%; Swiggy's −82 bps QoQ to −1.0% implies −0.2%). "
            "Instamart Q2FY26–Q1FY27 GOV from press reports of Swiggy letters; EBITDA % reconciles to reported (−12.1%, −11.4%, −10.9%, −9.8%, −9.7%). "
            "Blinkit contribution margin for Q3/Q4 FY26 not shown: not verified from a text source.")
T["A16"].alignment = Alignment(wrap_text=True)
T["A16"].font = Font(name=F, italic=True, size=9)
T.merge_cells("A16:I18")
T.row_dimensions[16].height = 30

def line_chart(title, cols, anchor, yfmt="0%"):
    ch = LineChart()
    ch.title = title
    ch.height, ch.width = 7.5, 16
    for ci in cols:
        ch.add_data(Reference(T, min_col=ci, min_row=4, max_row=14), titles_from_data=True)
    ch.set_categories(Reference(T, min_col=1, min_row=5, max_row=14))
    ch.y_axis.number_format = yfmt
    ch.roundedCorners = False
    ch.legend.position = "b"
    ch.legend.overlay = False
    ch.x_axis.delete = False
    ch.x_axis.tickLblPos = "low"
    ch.y_axis.delete = False
    T.add_chart(ch, anchor)

line_chart("Margin trend: Blinkit adj. EBITDA (% NOV) vs Instamart CM & adj. EBITDA (% GOV)", [4, 5, 8], "K4")
line_chart("Instamart orders per store per day", [9], "K20", "#,##0")

# ---------------------------------------------------------------- Insights
I = wb.create_sheet("Insights", 0)
I["A1"] = "SO WHAT — seven findings a founder or CFO would act on (evidence cells are live formulas)"
I["A1"].font = Font(name=F, bold=True, size=13)
I["A2"] = ("Headlines are written from the Base case. If you change Assumptions, check the live evidence columns still support each headline. "
           "All figures ₹ per order unless stated. Blinkit/Instamart = Q2 FY27; Zepto = Q4 FY26 (latest filing).")
I["A2"].font = Font(name=F, italic=True)
I["A2"].alignment = Alignment(wrap_text=True)
I.merge_cells("A2:I2")
I.row_dimensions[2].height = 32
header(I, 4, ["#", "Finding", "Evidence", "Blinkit", "Instamart", "Zepto", "So what (for a founder / CFO)"], [4, 40, 50, 12, 12, 12, 72])
SEL = lambda key, p, s: f"=Scenarios!{SCOL[(p, s)]}{SRW[key]}"
BEc = lambda key, p: f"='Break-even'!{PC[p]}{BR[key]}"
SEN = lambda row_off, p: f"=Sensitivity!{get_column_letter(3 + PLAYERS.index(p))}{LEV_TOP + row_off}"
findings = [
    ("Basket economics beat store density.",
     [("Orders per store per day", lambda p: f"={cal('opsd',p)}", NUM0),
      ("Contribution per order before store fixed costs", lambda p: BEc("unit_cm", p), RUPEE),
      ("Adj. EBITDA per order", lambda p: f"={cal('ebitda_rep',p)}", RUPEE)],
     "Zepto runs the busiest stores yet loses the most per order: each extra order loses money before rent. Chasing orders/store/day without fixing what an order earns makes losses bigger, not smaller."),
    ("Monetisation is the #1 lever for all three; rent is the least important.",
     [("₹/order gain: net revenue +10%", lambda p: SEN(1, p), RUPEE),
      ("₹/order gain: delivery cost −10%", lambda p: SEN(2, p), RUPEE),
      ("₹/order gain: rent −10%", lambda p: SEN(3, p), RUPEE)],
     "Ads, private label, and fees move EBITDA several times more than squeezing rent. A CFO should staff the ad-sales and private-label teams before renegotiating leases."),
    ("Blinkit is profitable, but the cushion is thin.",
     [("Today's orders/store/day", lambda p: BEc("current", p), NUM0),
      ("Fully-loaded break-even orders/day", lambda p: BEc("be_full", p), NUM0),
      ("Bear-case quarterly adj. EBITDA (₹ Cr)", lambda p: SEL("eb_q", p, "Bear"), NUM0)],
     "Only ~12% above fully-loaded break-even. A 10% density dip plus a modest price war flips it back to a loss. With ~750 new stores due by Mar-27, pace openings to where existing stores are already dense."),
    ("Density alone won't deliver Blinkit's 6% steady-state margin.",
     [("Model margin at ₹11 lakh NOV/store/day", lambda p: BEc("ss_margin_model", p) if p == "Blinkit" else None, PCT),
      ("Extra ₹/order needed to hit 6%", lambda p: BEc("ss_gap", p) if p == "Blinkit" else None, RUPEE),
      ("Bull-case adj. EBITDA margin", lambda p: SEL("eb_m", p, "Bull"), PCT)],
     "Hitting the target needs ~₹20/order more from ads/private label/fees on top of busier stores — the Bull case (density + ₹10 monetisation + 5% bigger baskets) gets close. Track ad income per order, not just store throughput."),
    ("Instamart: management's arithmetic holds, but only if contribution rises ~₹37/order.",
     [("EBITDA/order at 2.3x scale + ₹30 contribution", lambda p: BEc("im_ebitda_target", p) if p == "Instamart" else None, RUPEE),
      ("EBITDA/order at 2.3x scale, today's contribution", lambda p: BEc("im_ebitda_scale_only", p) if p == "Instamart" else None, RUPEE),
      ("Store break-even vs today (orders/day)", lambda p: BEc("be_store", p) if p == "Instamart" else None, NUM0)],
     "Scale fixes overhead (₹62 → ₹27/order) but not contribution. The average store needs ~1,800 orders/day to cover its own costs vs 1,192 today — fill existing stores and lift revenue per order before adding many more."),
    ("Zepto cannot reach store break-even at any density with today's gross profit per order.",
     [("Contribution per order before store fixed", lambda p: BEc("unit_cm", p) if p == "Zepto" else None, RUPEE),
      ("₹/order needed for store break-even at 2,140 orders/day", lambda p: f"='Break-even'!{PC[p]}{BR['fixed_day']}/'Break-even'!{PC[p]}{BR['current']}-'Break-even'!{PC[p]}{BR['unit_cm']}" if p == "Zepto" else None, RUPEE),
      ("Gross profit per order", lambda p: f"={cal('net_rev',p)}", RUPEE)],
     "The fix is margin per order (~₹18 more just to cover store costs; ~₹59 more for EBITDA break-even), not more orders. Holds whichever way the unexplained ₹13.20 is treated: as a fixed store cost, store-level break-even is ~7,400 orders/day; as head-office overhead, ~3,500 — both above 2,140 (Sensitivity Table 4). This is the core question for Zepto's IPO story."),
    ("Head-office overhead is similar in ₹/day across players — scale decides who carries it.",
     [("Central overhead per day (₹ Cr)", lambda p: f"={cal('overhead_day',p)}", NUM2),
      ("Central overhead per order", lambda p: f"={cal('overhead',p)}", RUPEE),
      ("Orders in period (mn)", lambda p: f"={ref('orders',p)}", NUM1)],
     "All three spend ~₹9–10 Cr/day on tech, corporate and brand. Blinkit spreads it over ~3x Instamart's orders. For a sub-scale player, every rupee of central cost needs a clear path to being spread over more orders."),
]
r = 5
for n, (head, evid, sowhat) in enumerate(findings, 1):
    start = r
    for label, fn, fmt in evid:
        I.cell(row=r, column=3, value=label).font = BLACK
        for i, p in enumerate(PLAYERS):
            f = fn(p)
            c = I.cell(row=r, column=4 + i, value=f if f else "—")
            c.number_format, c.font = fmt, Font(name=F, color="008000" if f else "808080")
            c.alignment = Alignment(horizontal="right")
        r += 1
    I.merge_cells(start_row=start, start_column=1, end_row=r - 1, end_column=1)
    I.merge_cells(start_row=start, start_column=2, end_row=r - 1, end_column=2)
    I.merge_cells(start_row=start, start_column=7, end_row=r - 1, end_column=7)
    a = I.cell(row=start, column=1, value=n); a.font = BOLD; a.alignment = Alignment(vertical="top")
    b = I.cell(row=start, column=2, value=head); b.font = BOLD; b.alignment = Alignment(wrap_text=True, vertical="top")
    w = I.cell(row=start, column=7, value=sowhat); w.font = BLACK; w.alignment = Alignment(wrap_text=True, vertical="top")
    for rr in range(start, r):
        I.row_dimensions[rr].height = 30
        for cc in range(1, 8):
            I.cell(row=rr, column=cc).border = Border(bottom=THIN) if rr == r - 1 else Border()
    r += 0
I.freeze_panes = "A5"

if __name__ == "__main__":
    import os
    os.makedirs(ROOT / "model", exist_ok=True)
    for ws in wb.worksheets:
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(OUT)
    print("saved", OUT)
