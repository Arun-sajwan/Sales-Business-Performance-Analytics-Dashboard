# Week 3 — Significant Business Findings

## Reporting scope and method

- **Source:** `data/processed/cleaned_superstore.csv`
- **Reporting cutoff:** December 5, 2026, inclusive.
- **Rows included:** 9,842 of 10,194; the 352 rows with later Order Dates are excluded from current-period reporting.
- **Included sales / profit:** $2,262,295.06 / $285,030.86.
- **Comparable growth:** Month, quarter, and year comparisons use the same calendar dates in the prior year. December 2026, 2026 Q4, and 2026 year-to-date are partial.
- **Reproducibility:** Run `scripts/week3_trend_analysis.py --as-of 2026-12-05`; detailed tables are in `findings/tables/`.

## Findings

### 1. Sales and profit are higher year to date, but Q4 profit is down on the comparable period

**Observation:** 2026 sales through December 5 are up year over year, while Q4 profit is lower than the equivalent period last year.

**Evidence:** Jan 1–Dec 5 sales were $681,328.24 in 2026 versus $540,119.24 in 2025 (**+26.1%**); profit was $88,660.39 versus $70,037.53 (**+26.6%**). Oct 1–Dec 5 sales were $222,865.03 versus $162,930.91 (**+36.8%**), but profit was $21,752.50 versus $25,566.88 (**−14.9%**).

**Business implication:** Revenue growth is not translating proportionally into profit in the latest quarter-to-date period. Review changes in product mix, discounts, and costs before interpreting the sales increase as improved performance.

**Limitation:** The latest periods are partial, and the data alone does not establish why profit changed.

### 2. Technology leads category sales and profit; Furniture has a much thinner margin

**Observation:** Technology is the largest category by sales and profit, while Furniture earns a small positive margin overall.

**Evidence:** Through the cutoff, Technology had $825,213.98 sales and $142,170.74 profit (17.23% margin). Furniture had $730,930.35 sales and $18,987.08 profit (2.60% margin). In full-year 2025 versus 2024, sales grew in all categories: Technology +39.0%, Office Supplies +35.4%, and Furniture +16.6%.

**Business implication:** Protect profitable Technology and Office Supplies performance. Furniture warrants margin-focused analysis rather than a blanket sales push.

**Limitation:** Category-level totals can hide individual product and transaction differences.

### 3. Furniture sub-category losses are concentrated in Tables, Bookcases, and Supplies

**Observation:** Three sub-categories have negative cumulative profit.

**Evidence:** Tables: −$16,908.04 profit on $199,773.20 sales (−8.46% margin); Bookcases: −$3,587.64 on $112,091.42 (−3.20%); Supplies: −$1,285.99 on $44,184.59 (−2.91%).

**Business implication:** These sub-categories are clear candidates for review of discounting, pricing, costs, and product-level mix.

**Limitation:** Losses identify where to investigate; they do not prove a specific cause or mean every item in the sub-category is unprofitable.

### 4. The West leads regional sales and profit; Central has the weakest regional margin

**Observation:** The West is the strongest region by total sales and profit, while Central has the lowest profit margin.

**Evidence:** West: $718,527.30 sales and $107,344.92 profit (14.94% margin). Central: $488,843.23 sales and $41,404.53 profit (8.47% margin).

**Business implication:** Preserve effective practices in the West and investigate Central's product mix, pricing, and cost drivers.

**Limitation:** Regional totals do not explain local market conditions or the causes of margin differences.

### 5. Consumer is the largest segment by sales and profit

**Observation:** Consumer contributes the highest cumulative sales and profit among the three customer segments.

**Evidence:** Consumer: $1,131,748.10 sales and $131,032.41 profit; Corporate: $701,443.49 sales and $95,145.03 profit; Home Office: $429,103.47 sales and $58,853.41 profit.

**Business implication:** Retain and serve the Consumer base while evaluating segment-level profitability and opportunities in the smaller segments.

**Limitation:** Segment totals are not adjusted for customer acquisition, service, or marketing costs.

### 6. A small number of products dominate the highest-revenue ranks, with profitability varying

**Observation:** The top-selling product by revenue is the Canon imageCLASS 2200 Advanced Copier, but high sales do not guarantee positive profit.

**Evidence:** The Copier generated $61,599.82 sales and $25,199.93 profit from 5 orders. Other top-revenue products include the Cisco TelePresence EX90 ($22,638.48 sales, −$1,811.08 profit) and Lexmark MX611dhe ($16,829.90 sales, −$4,589.97 profit).

**Business implication:** Monitor both revenue and profit for leading products; investigate high-revenue loss-making items before increasing promotion.

**Limitation:** Product counts and totals do not establish future demand or distinguish recurring from exceptional orders.

### 7. Historical monthly sales are strongest around September and November–December

**Observation:** Average monthly sales are higher in late-year months in the two complete interior years available.

**Evidence:** Across 2024–2025, average monthly sales were $86,517.42 in December, $77,692.26 in November, and $69,074.35 in September; February averaged $17,465.11. November 2026 is the single highest month in the cutoff-aligned data at $118,454.51.

**Business implication:** Use late-year patterns as a hypothesis for inventory and campaign planning, and monitor demand as the season unfolds.

**Limitation:** Two complete years provide limited evidence for seasonality; monthly variation does not establish a recurring cause. December 2026 is only observed through December 5 and is not comparable to a full December.

## Important reporting caveats

- The source spans January 3, 2023 to December 30, 2026. Transactions dated after the December 5, 2026 cutoff are not included in the reported current results.
- Of the 10,194 source rows, 352 rows dated after the cutoff represent $64,239.29 sales and $7,265.96 profit. These should only be included in a later-period report after that period is observed and approved.
- Partial 2026 month, quarter, and year totals are explicitly marked in the generated tables. Do not compare them with full prior periods.
- Sales and profit patterns are descriptive. No causal claims are made.
