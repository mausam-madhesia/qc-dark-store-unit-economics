"""Generates README charts from the RECALCULATED model (values read from the .xlsx, never retyped).
Run after: python build_model.py && recalc.  Usage: python scripts/make_charts.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import load_workbook

from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model" / "qc_unit_economics.xlsx"
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)
PLAYERS = ["Blinkit", "Instamart", "Zepto"]
COL = {"Blinkit": "#257de0", "Instamart": "#f47230", "Zepto": "#00b894"}   # validated slots 1-3
TEXT, TEXT2, GRID, NEG = "#191919", "#666666", "#e6e6e6", "#9c9c9c"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": TEXT2,
                     "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlecolor": TEXT, "figure.dpi": 150})

wb = load_workbook(MODEL, data_only=True)

def rows(sheet, keycol=1):
    ws, d = wb[sheet], {}
    for row in ws.iter_rows(min_row=5, values_only=True):
        if row[0]:
            d[row[0]] = row
    return d

cal, sp = rows("Calibration"), rows("Store P&L")
val = lambda d, k, p: d[k][2 + PLAYERS.index(p)]
SOURCE = "Source: Eternal & Swiggy Q2 FY27 shareholder letters; Zepto UDRHP-I (Q4 FY26). Cost split partly estimated — see Assumptions tab."

def sg(v, d=0):
    """signed number with a true minus sign"""
    return f"{v:+,.{d}f}".replace("-", "−")

def foot(fig, extra=""):
    fig.text(0.01, 0.01, SOURCE + extra, fontsize=7, color=TEXT2, ha="left")

# 1 ── Per-order waterfall, small multiples
steps = [("Net revenue", "net_rev", +1), ("Delivery", "delivery", -1), ("Picking/pack/pay", "other_var", -1),
         ("Residual", "residual", -1), ("Store fixed", "store_fixed_po", -1), ("Central overhead", "overhead", -1)]
fig, axes = plt.subplots(1, 3, figsize=(13, 4.6), sharey=True)
for ax, p in zip(axes, PLAYERS):
    level, labels = 0, []
    for i, (lab, key, sgn) in enumerate(steps):
        v = val(cal, key, p)
        if sgn > 0:
            ax.bar(i, v, color=COL[p], width=0.62)
            ax.text(i, v + 3, f"₹{v:.0f}", ha="center", va="bottom", fontsize=8, color=TEXT)
            level = v
        else:
            ax.bar(i, -v, bottom=level, color=NEG, width=0.62, edgecolor="white", linewidth=1)
            ax.text(i, level + 3, f"−{v:.0f}", ha="center", va="bottom", fontsize=8, color=TEXT2)
            level -= v
        labels.append(lab)
    eb = val(cal, "ebitda_rep", p)
    ax.bar(len(steps), eb, color=COL[p], width=0.62, hatch="///" if eb < 0 else None, edgecolor="white")
    ax.text(len(steps), max(eb, 0) + 3, f"₹{sg(eb,1)}", ha="center", va="bottom", fontsize=9, fontweight="bold", color=TEXT)
    labels.append("Adj. EBITDA")
    ax.axhline(0, color=TEXT2, linewidth=0.8)
    ax.set_ylim(-80, 175)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=40, ha="right", fontsize=8)
    ax.set_title({"Blinkit": "Blinkit (Q2 FY27)", "Instamart": "Instamart (Q2 FY27)", "Zepto": "Zepto (Q4 FY26)"}[p], color=TEXT)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
axes[0].set_ylabel("₹ per order")
fig.suptitle("Where ₹ per order goes — Blinkit keeps ₹144 per order, Zepto ₹68", fontweight="bold", x=0.01, ha="left", fontsize=13)
fig.tight_layout(rect=(0, 0.04, 1, 0.94))
foot(fig, " Hatched = loss.")
fig.savefig(f"{OUT}/1_per_order_waterfall.png")
plt.close(fig)

# 2 ── EBITDA per order vs store density (break-even curves)
fig, ax = plt.subplots(figsize=(9, 5))
xs = list(range(600, 4001, 25))
for p in PLAYERS:
    unit = val(sp, "nr_po", p) - val(sp, "var_po", p)
    fixed, ovh_day = val(sp, "fixed_day", p), val(sp, "ovh_day", p)
    # same logic as the Break-even tab: store fixed cost AND allocated overhead per store/day spread over more orders
    ys = [unit - (fixed + ovh_day) / x for x in xs]
    ax.plot(xs, ys, color=COL[p], linewidth=2)
    x0 = val(sp, "opsd", p)
    y0 = unit - (fixed + ovh_day) / x0
    ax.scatter([x0], [y0], color=COL[p], s=60, zorder=3, edgecolor="white", linewidth=2)
    ax.annotate(f"{p} today\n{x0:,.0f} orders/day, ₹{sg(y0)}", (x0, y0), xytext=(10, -28 if p != "Blinkit" else 10),
                textcoords="offset points", fontsize=8.5, color=TEXT)
    ax.text(xs[-1] + 40, ys[-1], p, color=TEXT, fontsize=9, va="center", fontweight="bold")
ax.axhline(0, color=TEXT2, linewidth=1)
ax.text(610, 2, "break-even", fontsize=8, color=TEXT2, va="bottom")
ax.set_xlim(600, 4400)
ax.set_xlabel("Orders per store per day")
ax.set_ylabel("Adj. EBITDA per order (₹)")
ax.grid(color=GRID, linewidth=0.6)
ax.set_title("Busier stores help — but at today's per-order economics only Blinkit clears break-even", loc="left")
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.text(0.01, 0.01, "Source: Eternal/Swiggy Q2 FY27 letters; Zepto UDRHP-I. Store fixed + allocated overhead per store/day held constant. Estimates: see Assumptions.", fontsize=7, color=TEXT2)
fig.savefig(f"{OUT}/2_breakeven_density.png")
plt.close(fig)

# 3 ── Trend: margins over time (same unit: % of own order value)
T = wb["Trend"]
q, blk, im = [], [], []
for row in T.iter_rows(min_row=5, max_row=14, values_only=True):
    q.append(row[0]); blk.append(row[3]); im.append(row[7])   # D = Blinkit adj. EBITDA % NOV (formula), H = Instamart % GOV
fig, ax = plt.subplots(figsize=(9, 4.6))
ax.plot(q, [v * 100 for v in blk], color=COL["Blinkit"], linewidth=2, marker="o", markersize=5)
iq = [x for x, v in zip(q, im) if v is not None]
iv = [v * 100 for v in im if v is not None]
ax.plot(iq, iv, color=COL["Instamart"], linewidth=2, marker="o", markersize=5)
ax.text(len(q) - 1 + 0.15, blk[-1] * 100, f"Blinkit {sg(blk[-1]*100,1)}% of NOV", color=TEXT, fontsize=9, va="center")
ax.text(len(q) - 1 + 0.15, iv[-1], f"Instamart {sg(iv[-1],1)}% of GOV", color=TEXT, fontsize=9, va="center")
ax.annotate(f"Low: {sg(min(blk)*100,1)}%", (blk.index(min(blk)), min(blk) * 100), xytext=(8, -4), textcoords="offset points", fontsize=8, color=TEXT2)
ax.axhline(0, color=TEXT2, linewidth=0.8)
ax.set_xlim(-0.3, len(q) + 1.8)
ax.set_ylabel("Adj. EBITDA margin (%)")
ax.grid(axis="y", color=GRID, linewidth=0.6)
ax.tick_params(axis="x", labelsize=8)
ax.set_title("Blinkit reached EBITDA break-even in Q3 FY26; Instamart is still ~10% below zero", loc="left")
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.text(0.01, 0.01, "Source: HDFC Securities table of Eternal letters (Blinkit); Swiggy letters & press (Instamart GOV, EBITDA). Bases differ: NOV vs GOV.",
         fontsize=7, color=TEXT2)
fig.savefig(f"{OUT}/3_margin_trend.png")
plt.close(fig)

# 4 ── Lever ranking (grouped horizontal bars)
S = wb["Sensitivity"]
lev = {}
for row in S.iter_rows(values_only=True):
    if isinstance(row[1], str) and ("+10%" in row[1] or "−10%" in row[1]) and isinstance(row[2], (int, float)):
        lev[row[1]] = row[2:5]
names = list(lev.keys())[::-1]
fig, ax = plt.subplots(figsize=(9, 5))
h = 0.26
for j, p in enumerate(PLAYERS):
    ys = [i + (1 - j) * h for i in range(len(names))]
    vals = [lev[n][j] for n in names]
    ax.barh(ys, vals, height=h - 0.03, color=COL[p], label=p)
    for y, v in zip(ys, vals):
        ax.text(v + 0.2, y, f"₹{v:.1f}", va="center", fontsize=7.5, color=TEXT)
ax.set_yticks(range(len(names)))
ax.set_yticklabels(names)
ax.set_xlabel("Adj. EBITDA gain, ₹ per order")
ax.legend(frameon=False, loc="lower right")
ax.grid(axis="x", color=GRID, linewidth=0.6)
ax.set_axisbelow(True)
ax.set_title("Pull monetisation first; rent is the weakest lever for everyone", loc="left")
fig.tight_layout(rect=(0, 0.04, 1, 1))
foot(fig, " 10% improvement in each lever.")
fig.savefig(f"{OUT}/4_lever_ranking.png")
plt.close(fig)

# 5 ── Scenarios (dot range)
SC = wb["Scenarios"]
sc = {}
for row in SC.iter_rows(min_row=6, values_only=True):
    if row[0] == "eb_po":
        sc = row[2:11]
        break
fig, ax = plt.subplots(figsize=(9, 3.6))
for i, p in enumerate(PLAYERS):
    bear, base, bull = sc[3 * i: 3 * i + 3]
    y = len(PLAYERS) - 1 - i
    ax.plot([bear, bull], [y, y], color=COL[p], linewidth=2, alpha=0.5)
    for v, lab, mk in [(bear, "Bear", "o"), (base, "Base", "D"), (bull, "Bull", "o")]:
        ax.scatter([v], [y], color=COL[p], s=70 if lab == "Base" else 45, marker=mk, zorder=3, edgecolor="white", linewidth=1.5)
        ax.text(v, y + 0.2, f"{lab}\n₹{sg(v)}", ha="center", fontsize=7.5, color=TEXT)
ax.axvline(0, color=TEXT2, linewidth=1)
ax.set_yticks(range(len(PLAYERS)))
ax.set_yticklabels(PLAYERS[::-1])
ax.set_ylim(-0.5, len(PLAYERS) - 0.2)
ax.set_xlabel("Adj. EBITDA per order (₹)")
ax.grid(axis="x", color=GRID, linewidth=0.6)
ax.set_title("Only Blinkit is profitable in Base and Bull; no scenario rescues Instamart or Zepto", loc="left")
fig.tight_layout(rect=(0, 0.06, 1, 1))
foot(fig, " Levers on Assumptions §6.")
fig.savefig(f"{OUT}/5_scenarios.png")
plt.close(fig)
print("charts written")
