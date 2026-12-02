"""Regenerates DATA_SOURCES.md from data/data_register.csv."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(ROOT / "data" / "data_register.csv", encoding="utf-8")))
out = ["# Data sources", "",
       "Every input used in the model, with its tag, source and date. **Reported** = company filing or shareholder letter (or a broker table reproducing it). "
       "**Reported (UDRHP)** = Zepto's SEBI prospectus. **Derived** = arithmetic on reported figures. **Estimate** = not disclosed by any company; press or industry range.", "",
       "Machine-readable version: [`data/data_register.csv`](data/data_register.csv). Data as of 2 December 2026.", ""]
for player in ["Blinkit", "Instamart", "Zepto", "Industry"]:
    out += [f"## {player}", "", "| ID | Metric | Period | Value | Unit | Tag | Source | Date | Note |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["player"] == player:
            src = f"[{r['source']}]({r['url'].replace(' ', '%20')})"
            out.append("| " + " | ".join([r["id"], r["metric"], r["period"], r["value"], r["unit"], r["tag"], src, r["source_date"], r["note"]]).replace("\n", " ") + " |")
    out.append("")
out += ["## Known gaps and conflicts", "",
        "- Blinkit contribution margin for Q3 FY26 and Q4 FY26 is not used: the shareholder-letter tables are images and no text source was verified.",
        "- Blinkit adj. EBITDA margin history: broker tables print Q1 FY25–Q2 FY26 margins as % of revenue. The model stores ₹ Cr and computes % of NOV itself (Trend tab).",
        "- Instamart Q1 FY27 contribution margin: one Inc42 article says +0.2% of GOV; Swiggy's Q2 FY27 letter (−82 bps QoQ to −1.0%) implies −0.2%. The model uses −0.2%.",
        "- Zepto's UDRHP cost lines (supply-chain variable ₹61.24 + marketing ₹1.01 + fixed ₹52.34) sum to ₹114.59 vs total cost per order ₹127.79; the ₹13.20 gap is shown as a residual and tested in Sensitivity Table 4 (as a per-order cost, a fixed store cost, or head-office overhead).",
        "- Store size, rent, fixed staff and utilities are estimates (peach cells on the Assumptions tab) and are stress-tested in the Sensitivity tab.", ""]
(ROOT / "DATA_SOURCES.md").write_text("\n".join(out), encoding="utf-8")
print("DATA_SOURCES.md written")
