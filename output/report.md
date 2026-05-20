# Retail Sales Analysis Report
**Generated:** 2026-05-20  
**Source:** `output/sales_data.csv` · 500 rows · 2025-05-21 → 2026-05-20

---

## Data Profile

| Field | Type | Missing | Notes |
|---|---|---|---|
| date | date string | 0 | 2025-05-21 to 2026-05-20 |
| product_category | categorical | 0 | 5 values |
| region | categorical | 0 | 5 values |
| sales_amount | float (USD) | 0 | min $19.89 · max $27,795.19 |
| units_sold | integer | 0 | min 1 · max 40 · mean 20.8 |
| customer_segment | categorical | 0 | 4 values |

500 rows · 6 columns · no missing values.

---

## Assumptions

- Sales amount is in USD. No currency conversion applied.
- 2025-05 contains only 10 days (dataset starts 2025-05-21). It is included in the monthly trend table but excluded from month-over-month comparisons to avoid distortion.
- "Revenue" = sum of `sales_amount`. No cost or margin data available — this is gross sales, not net revenue.
- Rows are transactions, not unique customers. One customer may appear across multiple rows.
- Seasonal patterns are present in the data (built into the generator) and are treated as real signal.

---

## Headline

**Electronics generates 47.7% of total revenue ($725K) from just 17.6% of transactions (88 of 500), with an average sale of $8,245 — nearly 5× the next-highest category (Home at $3,973 avg).**

Total portfolio revenue over 12 months: **$1,520,894.82**

---

## 1. Revenue by Region — Ranked
*Q: Which regions drive the most revenue and where should we concentrate resources?*

| Rank | Region | Revenue | Share | Units Sold |
|---|---|---|---|---|
| 1 | **East** | $413,813.81 | **27.2%** | 2,156 |
| 2 | **North** | $329,639.20 | **21.7%** | 2,012 |
| 3 | South | $270,415.78 | 17.8% | 1,836 |
| 4 | West | $256,751.13 | 16.9% | 2,252 |
| 5 | Central | $250,274.90 | 16.5% | 2,143 |
| | **Total** | **$1,520,894.82** | 100% | 10,399 |

**Key findings:**
- East + North account for **48.9%** of revenue — nearly half the business — despite being 2 of 5 regions.
- The bottom three (South, West, Central) are tightly bunched within a **$20K band** ($250K–$270K), suggesting similar performance ceilings with no clear #3 breakout.
- West leads in units sold (2,252) but ranks #4 in revenue, signalling a lower average transaction value — likely skewed toward Food and Apparel rather than Electronics.

---

## 2. Top 3 Product Categories
*Q: Which categories drive the most revenue, and how efficient are they per transaction?*

| Rank | Category | Revenue | Share | Transactions | Avg Sale | Units |
|---|---|---|---|---|---|---|
| 1 | **Electronics** | $725,536.26 | **47.7%** | 88 | **$8,244.73** | 1,784 |
| 2 | **Home** | $393,281.16 | **25.9%** | 99 | $3,972.54 | 2,118 |
| 3 | **Apparel** | $185,437.07 | **12.2%** | 108 | $1,717.01 | 2,247 |
| — | Beauty | $139,356.87 | 9.2% | 94 | $1,482.52 | 1,973 |
| — | Food | $77,283.46 | 5.1% | 111 | $696.25 | 2,277 |
| | **Total** | **$1,520,894.82** | 100% | 500 | $3,041.79 | 10,399 |

**Key findings:**
- Electronics + Home = **73.6% of revenue** from 37.4% of transactions. These two categories are the engine of the business.
- Electronics has the *fewest* transactions (88) but the highest average sale ($8,245). It is a high-value, low-volume category — highly sensitive to churn or demand drop.
- Food has the most transactions (111) but generates only 5.1% of revenue ($696 avg). High operational cost relative to contribution.
- Apparel: solid #3 with 12.2% share, but avg sale ($1,717) is just 43% of Home — worth investigating whether bundling or upsell opportunities exist.

---

## 3. Monthly Revenue Trend
*Q: When does revenue peak and where are the soft spots in the calendar?*

| Month | Revenue | Units | vs. Prior Month |
|---|---|---|---|
| 2025-05 ⚠️ | $12,749 | 155 | — (partial: 10 days) |
| 2025-06 | $124,560 | 706 | — (first full month) |
| 2025-07 | $98,548 | 929 | −21.0% |
| 2025-08 | $106,382 | 840 | +7.9% |
| 2025-09 | $88,076 | 654 | −17.2% |
| 2025-10 | $166,970 | 834 | +89.6% |
| 2025-11 | $180,544 | 972 | +8.1% |
| **2025-12** | **$204,178** | 894 | **+13.1%** | 
| 2026-01 | $94,404 | 825 | −53.8% |
| 2026-02 | $59,611 | 755 | −36.9% |
| **2026-03** | **$169,405** | **1,253** | **+184.2%** |
| 2026-04 | $127,306 | 957 | −24.9% |
| 2026-05 ⚠️ | $88,162 | 625 | — (partial: 20 days) |

**Key findings:**
- **Q4 2025 (Oct–Dec) is peak season:** $551,692 — **36.2% of annual revenue** in 3 months.
- December is the single strongest month at **$204,178**.
- **February is the weakest full month** at $59,611 — a natural trough post-holiday, but a 37% drop from January warrants attention.
- **March 2026 is a notable outlier:** $169,405 with the highest unit count (1,253). Revenue and volume both spike — consistent with a clearance or promotional period driving high-unit, moderate-value transactions.
- Jul–Sep forms a mid-year soft patch ($88K–$106K range) before the Q4 acceleration.

---

## 4. Customer Segment Breakdown
*Q: Which customer segments generate the most revenue and have the highest transaction value?*

| Segment | Revenue | Share | Transactions | Avg Sale | Units |
|---|---|---|---|---|---|
| **Enterprise** | $499,180.58 | **32.8%** | 156 | $3,199.88 | 3,284 |
| **Online** | $396,318.31 | **26.1%** | 126 | $3,145.38 | 2,539 |
| Wholesale | $339,888.16 | 22.3% | 110 | $3,089.89 | 2,379 |
| Retail | $285,507.77 | 18.8% | 108 | $2,643.59 | 2,197 |
| **Total** | **$1,520,894.82** | 100% | 500 | $3,041.79 | 10,399 |

**Key findings:**
- Enterprise is the largest segment at **32.8% of revenue** ($499K) and the most transactions (156).
- **Average sale is remarkably consistent** across all four segments: $2,644–$3,200. The revenue gap between segments is driven primarily by *transaction volume*, not average order size — which means growing any segment is a volume problem, not a pricing problem.
- Retail has both the fewest transactions (108) and the lowest average sale ($2,644) — the weakest performing segment on both dimensions.
- Online at $3,145 avg sale is within 2% of Enterprise ($3,200) — a strong signal that the online channel punches above its weight and may be under-invested.

---

## Summary

| Dimension | Top Performer | Key Risk |
|---|---|---|
| Region | East (27.2%, $414K) | West: high units, low revenue — mix problem |
| Category | Electronics (47.7%, $725K) | Single-category dependency — 1 in 2 dollars |
| Month | December ($204K) | Feb trough ($60K) and Jul–Sep soft patch |
| Segment | Enterprise (32.8%, $499K) | Retail: lowest avg sale and fewest transactions |

**Single biggest risk:** Electronics concentration. Nearly half of all revenue comes from one category across only 88 transactions. A demand shift or supply disruption would immediately affect the top line.
