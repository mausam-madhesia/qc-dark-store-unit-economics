# Quick-commerce dark-store unit economics: Blinkit vs Instamart vs Zepto

A per-order and per-store P&L model for India's three largest quick-commerce platforms. It is built from public filings, matched exactly to each company's reported contribution and adjusted EBITDA, and uses live Excel formulas throughout.

**The question:** what does one order and one dark store actually earn, how busy must a store be to break even, and which lever matters most?

> **Short answer:** order density is not the moat; what each order earns is. Zepto runs the busiest stores (2,140 orders/store/day) and still loses ₹59 per order. Blinkit runs ~1,718 and makes ₹4.6. For all three, a 10% gain in net revenue per order is worth 9–18× more than a 10% cut in rent.

---

## Why it matters

Indian quick commerce has moved from land-grab to unit economics. Blinkit (Eternal) turned adjusted-EBITDA positive in Q3 FY26. Instamart (Swiggy) says its losses peaked in Q2 FY27. Zepto filed its updated IPO prospectus in June 2026 and then postponed the listing. Investors, founders and strategy teams are now asking the same three questions this model answers:

1. What does each order contribute after delivery and store costs?
2. How many orders per store per day are needed to break even?
3. What should management fix first?

## Approach

| Step | What I did |
|---|---|
| **1. Data** | 55 data points from Eternal and Swiggy shareholder letters (Q2 FY27), Zepto's SEBI UDRHP-I (Q4 FY26), a broker table that reproduces Eternal's letter, and industry reports. Every figure is tagged **Reported / Derived / Estimate** with its source and date. See [`DATA_SOURCES.md`](DATA_SOURCES.md). |
| **2. Normalise** | The three companies measure margin on different bases (Blinkit on NOV, Instamart on GOV, Zepto on NRV), and Blinkit's revenue now includes the goods it sells. So everything is compared in **₹ per order**, not % margin. |
| **3. Calibrate** | Net revenue, contribution and EBITDA per order come from the filings. Delivery, picking and store costs are estimates: Zepto's audited ₹45.74 delivery cost per order is used as a proxy for all three, and rent and staff use press ranges. Whatever reported cost these estimates don't explain is shown openly as a **residual** line, instead of being hidden in a plug. The model reproduces every reported figure exactly (check rows = 0). |
| **4. Model** | Per-order P&L → per-store daily P&L → payback on ₹2.5 Cr store capex (store-level and fully loaded) → break-even orders/day (store-level and fully loaded) → tests of management's own targets. |
| **5. Stress-test** | Bear / Base / Bull scenarios (drop-down), two-way sensitivity grids, a lever ranking, and a check on whether the unexplained ₹13.20 Zepto cost changes the conclusion. |

**Workbook tabs:** Insights · Sources · Assumptions *(the only typed inputs)* · Calibration · Per-Order P&L · Store P&L · Break-even · Scenarios · Sensitivity · Trend. The workbook has 802 formulas and zero errors.

## Results (Base case = latest reported quarter)

![Per-order waterfall](charts/1_per_order_waterfall.png)

| ₹ per order | Blinkit (Q2 FY27) | Instamart (Q2 FY27) | Zepto (Q4 FY26) |
|---|---|---|---|
| Order value (own basis) | 525 (NOV) | 708 (GOV) | 387 (NRV) |
| Net revenue kept by platform | **144.4** | 100.8 *(derived)* | 68.4 *(derived)* |
| Contribution before store fixed costs | **+42.57** | +13.88 | **−6.05** |
| Store contribution | +28.0 *(reported)* | −7.1 *(reported)* | −17.7 |
| Adjusted EBITDA | **+4.6** *(reported)* | −68.7 *(reported)* | −59.4 *(reported)* |
| Orders per store per day | 1,718 | 1,192 | 2,140 |
| Store break-even (orders/day) | **587** | 1,800 | not reachable |
| Fully-loaded break-even (orders/day) | **1,532** | 7,090 | not reachable |
| Store-level payback (before head-office costs) on ₹2.5 Cr capex | **~17 months** | never at today's density | never at today's density |
| Fully-loaded payback (after allocated head-office costs) | **~104 months** | never | never |

![Break-even curves](charts/2_breakeven_density.png)

### What a founder or CFO should take from this

1. **Basket economics beat store density.** Zepto's stores are 25% busier than Blinkit's, yet every Zepto order loses about ₹6 (−₹6.05) before store fixed costs. More orders make the loss bigger. The fix is gross profit per order (₹68 vs Blinkit's ₹144), not throughput.
2. **Monetisation is the #1 lever for all three; rent is the last.** A 10% lift in net revenue per order adds ₹14.4 / ₹10.1 / ₹6.8 per order. A 10% rent cut adds ₹0.8 / ₹1.2 / ₹0.6. Ads, private label and fees deserve management attention before lease renegotiations.
3. **Blinkit is profitable, but the cushion is thin.** It sits only 12% above fully-loaded break-even: a new store pays back its ₹2.5 Cr in ~17 months at store level, but ~104 months once its share of head-office cost is loaded. The Bear case (−10% density, −₹8 monetisation, +₹5 delivery) swings it to a −₹531 Cr quarter. With ~750 stores still due by March 2027, it should open them first where existing stores are already busy.
4. **Density alone won't deliver Blinkit's 6% steady-state target.** At management's ₹11 lakh NOV/store/day goal, the model gives ~2.2% EBITDA. The remaining ~₹20 per order must come from monetisation or cost.
5. **Instamart's management arithmetic holds, but only with ~₹37/order more contribution.** At 2.3× scale, overhead falls from ₹62 to ₹27 per order, so ₹30 of contribution would leave +₹3.2 EBITDA per order. With today's contribution, 2.3× scale still loses ₹34 per order.
6. **Zepto needs ~₹18/order more just to cover store costs at 2,140 orders/day**, and ~₹59/order for EBITDA break-even. This holds however the unexplained ₹13.20 cost line is treated: as a fixed store cost, store-level break-even would be ~7,400 orders/day; as head-office overhead outside the store, ~3,500 — both above today's 2,140 (Sensitivity Table 4).
7. **All three spend a similar ₹9–10 Cr/day on head office.** Blinkit spreads it over 3× Instamart's orders (₹23 vs ₹62 per order). Scale decides who can afford central costs.

![Lever ranking](charts/4_lever_ranking.png)
![Scenarios](charts/5_scenarios.png)
![Margin trend](charts/3_margin_trend.png)

## Limitations (read before quoting a number)

- **Cost split is partly estimated.** No company discloses delivery cost (except Zepto), rent, or store headcount. Totals match the filings exactly, but the split *within* them is my estimate. Blinkit's residual (₹40.6/order, ~8% of NOV) is cost I can't attribute. Likely items are mid-mile and mother warehouses, customer support, rider incentives above Zepto's average, and ramp-up costs of 308 new stores.
- **Different periods.** Zepto is private; its latest numbers are Q4 FY26 (from its June 2026 prospectus). Blinkit and Instamart are Q2 FY27.
- **Different bases.** NOV, GOV and NRV are not the same thing. % margins are shown only within a player, never compared across players.
- **Averages hide the spread.** This models the *average* store. Swiggy says 45%+ of its stores are contribution-positive and Blinkit says 96% of NOV comes from contribution-positive cities. A store-cohort model would be more precise.
- **Derived figures.** Instamart's Q2 FY27 revenue per order and Zepto's gross profit per order are arithmetic on reported numbers, not printed figures (tagged *Derived*). One press report gives Instamart's Q1 FY27 contribution as +0.2%; Swiggy's own bps change implies −0.2%, which is the figure used.
- **Some figures are reported via secondary sources.** Where the shareholder-letter tables are images, figures were taken from a broker note (HDFC Securities) or press reports that reproduce them. Each is cited.

## What v2 would do

- **Store cohorts:** model new (0–6 months) vs mature stores separately, to show how much of today's loss is ramp-up.
- **City tiers:** metro vs Tier-2 rents, wages and AOV (Eternal says Tier-2 AOV is 85–90% of metro).
- **Inventory-model switch:** model Instamart's move to owning inventory (Swiggy guides ~80 bps) and its working-capital cost.
- **Cash view:** add capex and working-capital cash flow to get free cash flow per order and store-level IRR.
- **Refresh:** update with Q3 FY27 results and Zepto's H1 FY27 numbers once its offer document is updated.

## Repository

```
├── README.md
├── DATA_SOURCES.md            # every input, with source, date and tag
├── data/data_register.csv     # same register, machine-readable
├── model/qc_unit_economics.xlsx
├── charts/                    # generated from the recalculated model
├── onepager/                  # 1-page PDF summary
└── scripts/
    ├── build_model.py         # writes the workbook (all formulas)
    ├── make_charts.py         # reads model values → charts
    ├── make_onepager.py       # reads model values → 1-page PDF
    └── make_data_sources.py   # data register → DATA_SOURCES.md
```

**Reproduce:** `pip install openpyxl matplotlib` → `python scripts/build_model.py` → open the workbook in Excel (or recalculate with LibreOffice) and save → `python scripts/make_charts.py` → `python scripts/make_onepager.py` → `python scripts/make_data_sources.py`.

*Independent analysis from public sources; not affiliated with Eternal, Swiggy or Zepto. Not investment advice. Data as of 2 December 2026.*
