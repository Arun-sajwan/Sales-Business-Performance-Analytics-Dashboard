# Week 3 Reporting Preparation

## Purpose

This document records the Day 1 preparation of reporting-ready Week 2 results for Week 3 trend analysis.

## Sources collected

- Week 2 KPI and dimension workbook: `Week2_KPI_Product_Customer_Region_Analysis\kpi_tables\week2_kpi_results.xlsx`
- Week 2 final documentation: `Week2_KPI_Product_Customer_Region_Analysis\WEEK2_FINAL_DOCUMENTATION.md`
- Week 2 integration notes: `Week2_KPI_Product_Customer_Region_Analysis\week2_integration_notes_Report.md`
- Presentation workbook: `Week2_KPI_Product_Customer_Region_Analysis\Dashbord_data_.xlsx`
- Processed source: `data/processed/cleaned_superstore.csv`
- Reusable KPI script: `Week2_KPI_Product_Customer_Region_Analysis\scripts\calculate_week2_kpis.py`

## Verified baseline

| KPI | Reporting value |
|---|---:|
| Total Sales | $2,326,534.35 |
| Total Profit | $292,296.81 |
| Profit Margin | 12.56% |
| Distinct Orders | 5,111 |
| Quantity Sold | 38,654 |
| Average Order Value | $455.20 |
| Distinct Customers | 804 |

## Reporting-ready tables created

The `reporting_tables.xlsx` workbook contains KPI, monthly, annual, category, sub-category, regional, segment, product, customer, reconciliation, and data-issue tables. Use `KPI Summary` and `Reconciliation` before publishing totals.

## Week 2 analysis summary

- **Technology** is the highest-sales category, with $839,893.28 in sales and a 17.45% profit margin.
- **West** is the highest-sales region, with $739,813.61 in sales and $110,798.82 in profit.
- **Home Office** has the highest profit margin at 14.02%.
- The West is the highest-profit region; it generated $110,798.82 in profit.
- Consumer is the largest customer segment by sales and profit.
- Furniture has the lowest category profit margin at 2.61%.
- Loss-making sub-categories retained in the reporting tables are: Tables, Bookcases, Supplies.
- Negative-profit transactions are valid business observations and should not be removed as outliers.

## Missing results and inconsistencies

1. The presentation workbook ends 2023-2025 annual coverage on 30 December, while the processed dataset includes 31 December records. 31 December differences must be disclosed or excluded consistently.
2. For the Week 3 analysis, the reporting cutoff is 5 December 2026. The 352 rows dated after this cutoff (176 orders, $64,239.29 sales and $7,265.96 profit) are excluded from observed-period reporting.
3. Partial periods must use an identical date range for comparison. The Week 3 trend script compares monthly, quarterly, and year-to-date results against the same calendar dates in the prior year.
4. A clean, reporting-ready customer analysis is included, but customer concentration should use the original customer grain and a selected reporting period.

## Reconciliation

- Category sales reconcile to the KPI baseline: $2,326,534.35.
- Regional sales reconcile to the KPI baseline: $2,326,534.35.
- Segment sales reconcile to the KPI baseline: $2,326,534.35.
- Monthly sales reconcile to the KPI baseline: $2,326,534.35.
- Full annual sales in the primary KPI workbook are $2,326,534.35.

## Week 3 handoff

Use the transaction-level dataset and the KPI formulas in the reconciliation table. Week 3 uses an inclusive 2026-12-05 cutoff, matching prior-year date ranges, and clearly marked partial periods. Confirm any later reporting cutoff before refreshing results.
