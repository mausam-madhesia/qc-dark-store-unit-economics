# Data sources

Every input used in the model, with its tag, source and date. **Reported** = company filing or shareholder letter (or a broker table reproducing it). **Reported (UDRHP)** = Zepto's SEBI prospectus. **Derived** = arithmetic on reported figures. **Estimate** = not disclosed by any company; press or industry range.

Machine-readable version: [`data/data_register.csv`](data/data_register.csv). Data as of 2 December 2026.

## Blinkit

| ID | Metric | Period | Value | Unit | Tag | Source | Date | Note |
|---|---|---|---|---|---|---|---|---|
| B01 | Net order value (NOV) | Q2FY27 | 20940 | INR Cr | Reported | [HDFC Securities Q2FY27 results review (table from Eternal shareholder letter)](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 | INR 209400 mn |
| B02 | Orders | Q2FY27 | 398.9 | mn | Reported | [HDFC Securities Q2FY27 results review; StartupFeed (Eternal Q2FY27 letter)](https://startupfeed.in/eternal-q2-profit-125-crore-blinkit-first-gain/) | 2026-10-21 |  |
| B03 | Net AOV (NOV per order) | Q2FY27 | 525 | INR | Reported | [HDFC Securities Q2FY27 results review](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 |  |
| B04 | Gross margin | Q2FY27 | 27.5 | % of NOV | Reported | [HDFC Securities Q2FY27 results review](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 | Gross profit INR 57600 mn / NOV 209400 mn |
| B05 | Contribution margin | Q2FY27 | 5.3 | % of NOV | Reported | [Business Standard; HDFC Securities](https://www.business-standard.com/amp/markets/news/eternal-eyes-faster-blinkit-expansion-as-margins-and-order-values-grow-126102201467_1.html) | 2026-10-22 | Contribution INR 11180 mn; flat vs Q1FY27 |
| B06 | Adjusted EBITDA | Q2FY27 | 184 | INR Cr | Reported | [StartupFeed / Eternal Q2FY27 shareholder letter](https://startupfeed.in/?p=13604) | 2026-10-21 | 0.9% of NOV |
| B07 | Stores (exit) | Q2FY27 | 2751 | # | Reported | [StartupFeed / Eternal Q2FY27 shareholder letter](https://startupfeed.in/eternal-q2-profit-125-crore-blinkit-first-gain/) | 2026-10-21 | 308 net adds in quarter |
| B08 | NOV per store per day | Q2FY27 | 9.02 | INR lakh | Reported | [StartupFeed / Eternal Q2FY27 shareholder letter](https://startupfeed.in/eternal-q2-profit-125-crore-blinkit-first-gain/) | 2026-10-21 | Management steady-state target INR 11 lakh |
| B09 | Monthly transacting customers | Q2FY27 | 37.0 | mn | Reported | [HDFC Securities Q2FY27 results review](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 |  |
| B10 | Steady-state capex per store (incl. warehousing) | Q1FY27 letter | 2.5 | INR Cr | Reported | [Eternal Q1FY27 shareholders' letter](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q1FY27_Results.pdf) | 2026-07-22 | vs INR 1 Cr earlier |
| B11 | Steady-state adj. EBITDA margin target | Q1FY27 letter | 6 | % of NOV | Reported | [Eternal Q1FY27 shareholders' letter](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q1FY27_Results.pdf) | 2026-07-22 | EBIT 4%; pre-tax ROCE 41.7% |
| B12 | Steady-state NOV per store per day | Q1FY27 letter | 11 | INR lakh | Reported | [Eternal Q1FY27 shareholders' letter](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q1FY27_Results.pdf) | 2026-07-22 | vs INR 7 lakh earlier |
| B13 | Net working capital (steady state) | Q1FY27 letter | 12 | days of NOV | Reported | [Eternal Q1FY27 shareholders' letter](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q1FY27_Results.pdf) | 2026-07-22 | 3.3% of NOV |
| B14 | Inventory losses | Q1FY27 | 1.8 | % of NOV | Reported | [Eternal Q1FY27 shareholders' letter](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q1FY27_Results.pdf) | 2026-07-22 | Included in COGS |
| B15 | Store target | Mar-27 | 3500 | # | Reported | [YourStory / Eternal Q2FY27](https://yourstory.com/2026/10/eternal-q2-net-profit-rises-92-fy27-revenue-up-78-percent) | 2026-10-21 | ~5000 by Mar-28 |
| B16 | Adj. EBITDA history (₹ Cr) | Q1FY25-Q2FY27 | -3,-8,-103,-178,-162,-156,4,37,102,184 | INR Cr | Reported | [Eternal shareholder letters via HDFC Securities table; each quarter cross-checked: Inc42 (Q1FY25 −3; Q2/Q3FY25 −8/−103), Outlook Business (Q4FY25 −178; Q1FY26 −162), StartupFeed (Q2FY26 −156), Trade Brains (Q3/Q4FY26 +4/+37)](https://inc42.com/buzz/zomato-q3-rising-quick-commerce-competition-hits-bottom-line) | 2026-10-22 | % of NOV computed in the model (Trend tab). Broker tables print Q1FY25–Q2FY26 margins as % of REVENUE (e.g. Q4FY25 −10.4% of revenue = −2.4% of NOV) — not used. |
| B17 | NOV history | Q1FY25-Q2FY27 | 4061,4928,6020,7362,9203,11679,13300,14386,17132,20940 | INR Cr | Reported | [HDFC Securities Q2FY27 results review](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 |  |
| B18 | Contribution margin Q2FY26 | Q2FY26 | 4.6 | % of NOV | Reported | [HDFC Securities Q2FY27 results review](https://www.hdfcsec.com/hsl.docs//Eternal%20-%20Q2FY27%20-%20HSIE-202610220731011935571.pdf) | 2026-10-22 | Q3FY26/Q4FY26 not yet verified |
| B19 | Stores (exit) history | Q2FY26-Q2FY27 | 1816,2027,2243,2443,2751 | # | Reported | [Business Standard; Storyboard18; Inc42; Eternal Q1FY27 letter; StartupFeed](https://inc42.com/buzz/eternal-q4-blinkits-adjusted-ebitda-jumps-9x-qoq-to-%E2%82%B937-cr/) | 2026-10-21 |  |
| B20 | Business model | FY26 | ~90% own inventory | text | Reported | [Inc42 (Eternal Q3FY26 letter)](https://inc42.com/?p=545894) | 2026-01-21 | Revenue now includes goods value -> use NOV not revenue for margins |

## Instamart

| ID | Metric | Period | Value | Unit | Tag | Source | Date | Note |
|---|---|---|---|---|---|---|---|---|
| I01 | GOV | Q2FY27 | 9230 | INR Cr | Reported | [Swiggy Q2FY27 press release & shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | +31.4% YoY |
| I02 | NOV | Q2FY27 | 6594 | INR Cr | Reported | [Swiggy Q2FY27 press release](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Press-release_Q2FY2027.pdf) | 2026-10-22 |  |
| I03 | Orders | Q2FY27 | 130.3 | mn | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 |  |
| I04 | AOV (GOV per order) | Q2FY27 | 708 | INR | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | Check: 130.3mn x 708 = INR 9225 Cr vs GOV 9230 |
| I05 | Net AOV | Q2FY27 | 506 | INR | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 |  |
| I06 | Contribution margin | Q2FY27 | -1.0 | % of GOV | Reported | [Swiggy Q2FY27 press release](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Press-release_Q2FY2027.pdf) | 2026-10-22 | -82 bps QoQ; +157 bps YoY |
| I07 | Adjusted EBITDA | Q2FY27 | -895 | INR Cr | Reported | [Swiggy Q2FY27 press release; Inc42](https://inc42.com/buzz/swiggy-to-begin-instamart-inventory-model-transition-eyes-pivot-within-three-quarters/) | 2026-10-22 | -9.7% of GOV |
| I08 | Dark stores (exit) | Q2FY27 | 1240 | # | Reported | [Swiggy Q2FY27 press release](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Press-release_Q2FY2027.pdf) | 2026-10-22 | 69 added |
| I09 | Orders per store per day | Q2FY27 | 1192 | # | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | +9.5% QoQ |
| I10 | Active dark store area | Q2FY27 | 5.21 | mn sq ft | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | Implies ~4200 sq ft per store (derived) |
| I11 | Contribution margin bridge Q2FY27 | Q2FY27 | take rate -140bps; habit/reactivation -100bps; mix -40bps; op leverage +60bps | bps of GOV | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 |  |
| I12 | Mgmt path to adj. EBITDA breakeven | Q2FY27 | 2.3x scale (INR 60000 Cr annualised NOV) and INR 30 contribution per order | text | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | 2/3 from revenue per order; 1/3 from cost per order |
| I13 | Inventory model benefit | Q2FY27 | 80 | bps of CM | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 | Transition from mid-Q3FY27 over 2-3 quarters |
| I14 | Adjusted revenue per order | Q1FY27 | 108 | INR | Reported | [Inc42 (Swiggy Q1FY27 letter)](https://inc42.com/?p=566455) | 2026-07-30 | vs INR 97 in Q4FY26 |
| I15 | Contribution margin history | Q4FY25-Q2FY27 | -5.6,-4.6,-2.6,-2.45,-1.8,-0.2,-1.0 | % of GOV | Reported/Derived | [Inc42; Swiggy letters; Q3FY26 derived from +65 bps QoQ to -1.8% in Q4FY26](https://inc42.com/?p=566455) | 2026-10-22 | CONFLICT: one Inc42 article says Q1FY27 +0.2%; Swiggy -82bps QoQ to -1.0% implies -0.2% -> using -0.2% |
| I16 | Adj. EBITDA history | Q2FY26-Q2FY27 | -849,-908,-858,-778,-895 | INR Cr | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 |  |
| I17 | Orders per store per day history | Q2FY26-Q2FY27 | 1025,1034,1093,1089,1192 | # | Reported | [Swiggy Q2FY27 shareholder letter](https://www.swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf) | 2026-10-22 |  |
| I18 | Contribution definition | — | adjusted revenue minus order-level costs incl. delivery, fulfilment and dark store expenses | text | Reported | [Inc42 citing Swiggy letter](https://inc42.com/?p=566455) | 2026-07-30 | Dark store rent is INSIDE contribution |

## Zepto

| ID | Metric | Period | Value | Unit | Tag | Source | Date | Note |
|---|---|---|---|---|---|---|---|---|
| Z01 | Orders | Q4FY26 | 210.01 | mn | Reported (UDRHP) | [Zepto UDRHP-I via ABI Analytics / Genvest](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 | Still private; IPO postponed Aug 2026 |
| Z02 | Orders per store per day | Q4FY26 | 2140 | # | Reported (UDRHP) | [Zepto UDRHP-I via Financial Express](https://www.magzter.com/stories/newspaper/Financial-Express-Kochi/ZEPTO-CUTS-COST-PER-ORDER-BUT-PROFITABILITY-REMAINS-ELUSIVE) | 2026-06-16 | FY26 avg 1677 |
| Z03 | Dark stores (exit) | Q4FY26 | 1139 | # | Reported (UDRHP) | [Zepto UDRHP-I via Technology Index](https://technologyindex.co/article/zepto-ipo-speed-scale-burn) | 2026-06-08 |  |
| Z04 | NRV per order | Q4FY26 | 390.8 | INR | Derived | [NRV INR 82072 mn / 210.01 mn orders (ABI Analytics)](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 | Pheonix Research reports INR 387 -> consistent |
| Z05 | Adj. EBITDA per order | Q4FY26 | -59.40 | INR | Reported (UDRHP) | [Zepto UDRHP-I via Inc42](https://inc42.com/buzz/zepto-fy26-loss-jumps-26-yoy-to-%e2%82%b95905-cr-revenue-doubles/) | 2026-06-09 | FY26 -78.75; FY25 -136.15 |
| Z06 | Total cost per order | Q4FY26 | 127.79 | INR | Reported (UDRHP) | [Zepto UDRHP-I via Financial Express](https://www.magzter.com/stories/newspaper/Financial-Express-Kochi/ZEPTO-CUTS-COST-PER-ORDER-BUT-PROFITABILITY-REMAINS-ELUSIVE) | 2026-06-16 | FY26 150.71; FY25 185.11 |
| Z07 | Supply chain variable cost per order | Q4FY26 | 61.24 | INR | Reported (UDRHP) | [Zepto UDRHP-I via ABI Analytics](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 |  |
| Z08 | Fixed cost per order | Q4FY26 | 52.34 | INR | Reported (UDRHP) | [Zepto UDRHP-I via ABI Analytics](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 | FY25 80.19 |
| Z09 | Digital marketing cost per order | Q4FY26 | 1.01 | INR | Reported (UDRHP) | [Zepto UDRHP-I via ABI Analytics](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 | FY25 33.75 |
| Z10 | Gross profit per order | Q4FY26 | 68.39 | INR | Derived | [= Adj. EBITDA/order (-59.40) + total cost/order (127.79)](https://www.abianalytics.com/Zepto_IPO_Summary.html) | 2026-06-08 | = 17.5% of NRV; consistent with ~18% GP/NRV (Finix School) |
| Z11 | Average delivery cost per order | FY26 | 45.74 | INR | Reported (UDRHP) | [Zepto UDRHP-I (investors.zepto.com)](https://investors.zepto.com/documents/Zepto%20Limited%20-%20UDRHP-I.pdf) | 2026-06-08 | FY25 45.80; FY24 42.05 |
| Z12 | Advertising revenue | FY26 | 1635.7 | INR Cr | Reported (UDRHP) | [Indian Television / Inc42](https://inc42.com/?p=560999) | 2026-06-09 | = INR 25.6 per order (derived) |
| Z13 | Net loss | FY26 | -5905.19 | INR Cr | Reported (UDRHP) | [Business Today](https://www.businesstoday.in/amp/markets/ipo-corner/story/zepto-files-udrhp-for-ipo-ed-summons-to-promoters-disclosed-key-details-you-should-know-535685-2026-06-09) | 2026-06-09 |  |

## Industry

| ID | Metric | Period | Value | Unit | Tag | Source | Date | Note |
|---|---|---|---|---|---|---|---|---|
| X01 | Dark store rent (NCR/Bengaluru) | 2025-26 | 100-180 | INR per sq ft per month | Estimate (press) | [Upstox citing landlord quotes](https://upstox.com/news/upstox-originals/investing/why-are-your-local-kirana-shops-rents-rising/article-192868/) | 2025-12 | Chennai/Hyderabad/Pune 70-110 |
| X02 | Typical dark store size | 2025-26 | 3000-8000 | sq ft | Estimate (press) | [Spherical Insights citing industry report](https://www.sphericalinsights.com/blogs/how-10-to-15-minute-delivery-platforms-are-rewriting-india-s-urban-commercial-property-map) | 2025-10 |  |
| X03 | Picker/packer wage (metro) | 2026 | 16000-20000 | INR per month | Estimate (press) | [Upstox (Flipkart Minutes article)](https://upstox.com/news/upstox-originals/investing/flipkart-minutes-is-finding-its-next-customers-in-smaller-cities-can-the-economics-work/article-201368/) | 2026 | Tier-2 12000-16000 |
| X04 | Rider payout per order (base) | 2025-26 | 15-27 | INR | Estimate (press) | [Financial Express](https://www.magzter.com/de/stories/newspaper/Financial-Express-Chandigarh/FEE-CUT-PAIN-FOR-DELIVERY-PARTNERS) | 2025-11-14 | Excl. incentives; Zepto all-in delivery cost 45.74 is the better anchor |
| X05 | Dark stores India | 2026 | ~7800 | # | Reported (CBRE) | [CBRE / The Federal](https://thefederal.com/category/business/india-quick-commerce-boom-75-million-sq-ft-urban-logistics-demand-2030-260888) | 2026-10-26 | ~27 mn sq ft |

## Known gaps and conflicts

- Blinkit contribution margin for Q3 FY26 and Q4 FY26 is not used: the shareholder-letter tables are images and no text source was verified.
- Blinkit adj. EBITDA margin history: broker tables print Q1 FY25–Q2 FY26 margins as % of revenue. The model stores ₹ Cr and computes % of NOV itself (Trend tab).
- Instamart Q1 FY27 contribution margin: one Inc42 article says +0.2% of GOV; Swiggy's Q2 FY27 letter (−82 bps QoQ to −1.0%) implies −0.2%. The model uses −0.2%.
- Zepto's UDRHP cost lines (supply-chain variable ₹61.24 + marketing ₹1.01 + fixed ₹52.34) sum to ₹114.59 vs total cost per order ₹127.79; the ₹13.20 gap is shown as a residual and tested in Sensitivity Table 4 (as a per-order cost, a fixed store cost, or head-office overhead).
- Store size, rent, fixed staff and utilities are estimates (peach cells on the Assumptions tab) and are stress-tested in the Sensitivity tab.
