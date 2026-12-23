# Week 4 Final Documentation

## Status and deliverables

Week 4 dashboard, reporting, and presentation files are prepared. The reporting snapshot is based on the cleaned transaction-level dataset and includes Order Dates through **December 7, 2026**.

| No. | Deliverable | Responsibility | Status and location |
|---|---|---|---|
| 1 | Interactive dashboard | M4 | Complete: [final Power BI workbook](../powerbi/sales_business_performance_dashboard.pbix); [interactive HTML preview](../dashboard_exports/sales_business_performance_executive_overview.html) |
| 2 | Final analytical report | M4 with M3 | Complete: [Final analytical report (PDF)](../final_report/final_analytical_report.pdf) |
| 3 | Documented code and GitHub repository | All members, coordinated by M4 | Complete: [Repository README](../../README.md) and project analysis code/notebooks |
| 4 | Final project presentation | M4 with all members | Complete: [Final presentation (PPTX)](../presentation/project_final_presentation.pptx) |

The report contains four pages and the presentation contains seven slides. Supporting report charts are saved in [final_report/figures](../final_report/figures). The [Power BI setup notes](../powerbi/POWER_BI_EXECUTIVE_OVERVIEW.md) document the model and visual setup.

## Reporting scope and validated KPIs

- **Source:** [cleaned_superstore.csv](../../data/processed/cleaned_superstore.csv)
- **Reporting cutoff:** December 7, 2026, inclusive. December 2026 is a partial month.
- **Rows through cutoff:** 9,852 order-item records.
- **Distinct orders:** 4,943.
- **Comparison policy:** Year-over-year comparisons use matching calendar dates in 2025 and 2026.

| KPI | Result | Calculation |
|---|---:|---|
| Total sales | $2,265,222.26 | Sum of Sales |
| Total profit | $282,347.07 | Sum of Profit |
| Profit margin | 12.46% | Total Profit / Total Sales |
| Distinct orders | 4,943 | Distinct count of Order ID |
| Average order value | $458.27 | Total Sales / Distinct orders |
| Quantity sold | 37,409 | Sum of Quantity |
| Distinct customers | 804 | Distinct count of Customer ID |

One row represents an order item, not an order. Order counts therefore use distinct Order IDs. Profit margin is calculated from aggregated profit and sales rather than averaged row-level margins.

## Principal findings

### Time trends

| Comparable period | 2026 result | 2025 result | Change |
|---|---:|---:|---:|
| Jan 1-Dec 7 sales | $684,255 | $543,998 | +25.8% |
| Jan 1-Dec 7 profit | $85,977 | $71,055 | +21.0% |
| Oct 1-Dec 7 sales | $225,792 | $166,809 | +35.4% |
| Oct 1-Dec 7 profit | $19,069 | $26,584 | -28.3% |

Q4-to-date sales increased while profit declined on the matching dates. This signals a need to investigate mix, discounts, pricing, and costs; the descriptive comparison does not establish a cause.

### Product and category performance

| Category | Sales | Profit | Profit margin |
|---|---:|---:|---:|
| Technology | $825,768.34 | $142,266.53 | 17.23% |
| Furniture | $731,012.73 | $19,012.62 | 2.60% |
| Office Supplies | $708,441.19 | $121,067.92 | 17.09% |

Tables (-$16,908.04), Bookcases (-$3,587.64), and Supplies (-$1,285.99) have negative cumulative profit. These are candidates for product-level review, not automatic removal.

### Regional and customer performance

- The West led regional sales and profit, with a 14.94% margin.
- Central had the lowest regional margin at 7.84%.
- Consumer was the largest customer segment by sales and profit.
- Home Office had the highest customer-segment margin.

## Dashboard scope and validation

The HTML dashboard provides date range, region, category, customer-segment, and ship-mode filters; KPI cards; monthly sales/profit trends; regional performance; category performance; and a profitability watch. Ship Mode is used only as a shipping filter, not as a sales channel.

The HTML dashboard snapshot was reconciled to the cleaned CSV through the cutoff for row count, sales, profit, and distinct orders. The validated totals are 9,852 rows, 4,943 orders, $2,265,222.26 sales, and $282,347.07 profit. Its filters include date range, region, category, customer segment, and ship mode.

The final [sales_business_performance_dashboard.pbix](../powerbi/sales_business_performance_dashboard.pbix) is a copy of the retained source [powerBi Dashboard.pbix](../powerbi/powerBi%20Dashboard.pbix). The final workbook contains one Overview page and 12 visual definitions; its archive integrity was checked. It was not opened, refreshed, or visually tested in Power BI Desktop in this environment. Before publication, verify its embedded model, filters, and rendered totals against this report snapshot.

## Recommendations

1. Investigate the Q4-to-date profit decline by product, discount, category, and region; monitor profit and margin alongside sales.
2. Review Furniture economics, especially Tables, Bookcases, and Supplies, at the product and transaction level before changing pricing or promotions.
3. Diagnose Central region's lower margin using comparable product mix, pricing, discounting, and delivery/cost context.
4. Protect profitable Technology and Office Supplies performance while using profit-based promotion guardrails.
5. Treat observed late-year demand as a planning hypothesis, not a forecast, until more complete years are available.

These are investigation and testing priorities, not causal conclusions.

## Limitations and reporting cautions

- December 2026 includes December 1-7 only; do not compare it with a full December.
- The source contains a Profit field but no separate cost field, so the project cannot independently validate the source profit calculation.
- The cleaned dataset has no return-status or sales-channel field. Do not infer either; a validated join or another source is needed for return analysis.
- Customer acquisition, service, and campaign costs are not available for customer-segment profitability.
- The final Power BI workbook should be refreshed and visually checked in Power BI Desktop before external use.

## GitHub packaging

The Week 4 deliverables to include are:

- [sales_business_performance_dashboard.pbix](../powerbi/sales_business_performance_dashboard.pbix)
- [final_analytical_report.pdf](../final_report/final_analytical_report.pdf)
- [project_final_presentation.pptx](../presentation/project_final_presentation.pptx)
- [README.md](../../README.md)
- [Interactive HTML dashboard preview](../dashboard_exports/sales_business_performance_executive_overview.html)

The PDF and PPTX are packaged outputs. No Week 4-specific generator script is included in the current repository. Existing analysis scripts and notebooks remain in their Week 1, Week 2, and Week 3 folders.
