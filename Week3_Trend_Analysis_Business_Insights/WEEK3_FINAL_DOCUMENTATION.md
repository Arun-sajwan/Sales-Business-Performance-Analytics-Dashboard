# Week 3 Final Documentation — Trend Analysis and Business Insights

## 1. Purpose and completion status

Week 3 analyzes sales and profit over time, compares periods, documents business findings, and proposes evidence-linked recommendations. The folder contains the trend-analysis notebook and reproducible script, supporting charts and tables, findings, and recommendations.

**Status:** Week 3 deliverables are prepared. The primary trend analysis was run and its cutoff, sales reconciliations, and partial-period labels were validated.

## 2. Source data and reporting policy

- **Transaction source:** [cleaned_superstore.csv](../data/processed/cleaned_superstore.csv)
- **Week 2 context and baseline:** [week2_results_summary.xlsx](week2_results_summary.xlsx) and [reporting_tables.xlsx](reporting_tables.xlsx)
- **Reporting cutoff used by the Week 3 trend analysis:** December 5, 2026, inclusive, on `Order Date`.
- **Source coverage:** January 3, 2023 to December 30, 2026; 10,194 order-item rows.
- **Rows included at the cutoff:** 9,842, representing 4,935 distinct orders, $2,262,295.06 sales, and $285,030.86 profit.
- **Rows after the cutoff:** 352 rows, representing $64,239.29 sales and $7,265.96 profit, are excluded from observed-period results.
- **Period comparisons:** Year-over-year comparisons use matching calendar dates in the previous year. December 2026, Q4 2026, and year 2026 are partial as of the cutoff.
- **Grain:** One source row is an order item, not a distinct order. Use distinct `Order ID` for order counts.

> **Cutoff note:** The report is explicitly as of December 5, 2026; it is not automatically updated to a later date. Before publishing as of a new date, rerun the analysis with the approved cutoff and refresh the findings, recommendations, and reporting notes.

## 3. Main analysis deliverables

### Primary trend analysis

- [Week3_Trend_Analysis.ipynb](notebooks/Week3_Trend_Analysis.ipynb) — Executable analysis of monthly, quarterly, yearly, product, category, regional, segment, and seasonal trends; includes cutoff policy, charts, and reconciliation assertions.
- [week3_trend_analysis.py](scripts/week3_trend_analysis.py) — Reproducible analysis and chart/table generator.
- [week3_trend_chart_analysis.md](week3_trend_chart_analysis.md) — Summary of key trend metrics and reporting limitations.
- [week3_reporting_prep.md](week3_reporting_prep.md) — Week 2 handoff, baseline, source issues, and Week 3 reporting policy.

Run from the repository root to regenerate Week 3 trend tables and visualizations:

```powershell
python Week3_Trend_Analysis_Business_Insights\scripts\week3_trend_analysis.py --as-of 2026-12-05
```

### Supporting analysis notebooks and scripts

- Date coverage:
  - [Day_11_Date_Coverage_and_Missing_Reporting_Periods.ipynb](notebooks/Day_11_Date_Coverage_and_Missing_Reporting_Periods.ipynb)
  - [day_11_date_coverage_analysis.py](scripts/day_11_date_coverage_analysis.py)
  - [Day_11_Date_Coverage_and_Missing_Reporting_Periods_Report.md](findings/Day_11_Date_Coverage_and_Missing_Reporting_Periods_Report.md)
- Unusual transactions and negative values:
  - [Day_12_Unusual_Transaction_and_Negative_Value_Analysis.ipynb](notebooks/Day_12_Unusual_Transaction_and_Negative_Value_Analysis.ipynb)
  - [day_12_unusual_transaction_analysis.py](scripts/day_12_unusual_transaction_analysis.py)
  - [Day_12_Unusual_Transaction_and_Negative_Value_Analysis_Report.md](findings/Day_12_Unusual_Transaction_and_Negative_Value_Analysis_Report.md)
- Additional monthly trend work:
  - [Monthly_Sales_Trends_Analysis.ipynb](notebooks/Monthly_Sales_Trends_Analysis.ipynb)
  - [Monthly_Revenue.ipynb](notebooks/Monthly_Revenue.ipynb)
  - [Monthly Sales Trends Analysis.xlsx](findings/Monthly%20Sales%20Trends%20Analysis.xlsx)
  - [Monthly Revenue & Profit Aggregation.xlsx](findings/Monthly%20Revenue%20%26Profit%20Aggregation.xlsx)
  - [Monthly Revenue & Profit Aggregation Report.docx](findings/Monthly%20Revenue%20%26Profit%20Aggregation%20Report.docx)

## 4. Findings and recommendations

- [KEY_FINDINGS_.md](findings/KEY_FINDINGS_.md) — Consolidated findings on period growth, categories, loss-making sub-categories, regions, customer segments, products, and seasonality.
- [RECOMMENDATIONS_.md](recommendations/RECOMMENDATIONS_.md) — Prioritized business actions with supporting findings, suggested measures, and validation caveats.
- [FINDINGS_TEMPLATE.md](findings/FINDINGS_TEMPLATE.md) — Reusable structure for evidence-linked findings.

## 5. Reporting workbooks and supporting trend charts

- [monthly_sales_charts.xlsx](monthly_sales_charts.xlsx) — Monthly sales/profit data and charts.
- [quarterly_sales_charts.xlsx](quarterly_sales_charts.xlsx) — Quarterly sales comparison and chart.
- [customer_trend_charts.xlsx](findings/customer_trend_charts.xlsx) — Segment-level quarterly sales and comparison charts.
- [product_category_trend_charts.xlsx](findings/product_category_trend_charts.xlsx) — Category and selected product trend charts.
- [regional_trend_charts.xlsx](findings/regional_trend_charts.xlsx) — Regional quarterly sales and comparison charts.
- [Monthly Revenue & Profit Aggregation.xlsx](findings/Monthly%20Revenue%20%26Profit%20Aggregation.xlsx) — Monthly revenue/profit series, growth, validation, and KPI summary.
- [Monthly Sales Trends Analysis.xlsx](findings/Monthly%20Sales%20Trends%20Analysis.xlsx) — Monthly/yearly trend tables and key findings.

## 6. Generated Week 3 tables

Generated CSVs are in [findings/tables/](findings/tables/):

- [week3_analysis_summary.csv](findings/tables/week3_analysis_summary.csv) — Cutoff, included/excluded records, and overall totals.
- [week3_monthly.csv](findings/tables/week3_monthly.csv) — Monthly sales, profit, orders, coverage, and comparable growth.
- [week3_quarterly.csv](findings/tables/week3_quarterly.csv) — Quarterly sales, profit, orders, coverage, and comparable growth.
- [week3_annual.csv](findings/tables/week3_annual.csv) — Annual totals and year-over-year comparison.
- [week3_category.csv](findings/tables/week3_category.csv) and [week3_subcategory.csv](findings/tables/week3_subcategory.csv) — Category and sub-category results.
- [week3_regions.csv](findings/tables/week3_regions.csv) and [week3_regional_quarterly.csv](findings/tables/week3_regional_quarterly.csv) — Regional totals and quarterly trend data.
- [week3_segments.csv](findings/tables/week3_segments.csv) — Customer-segment totals.
- [week3_products.csv](findings/tables/week3_products.csv) — Product-level sales, profit, order count, and margin.
- [week3_category_yearly.csv](findings/tables/week3_category_yearly.csv) — Category-by-year sales and profit.
- [week3_seasonality.csv](findings/tables/week3_seasonality.csv) — Monthly averages across complete interior years.

## 7. Generated visualizations and diagnostic outputs

The primary trend charts are in [visualizations/](visualizations/):

- [week3_monthly_sales.png](visualizations/week3_monthly_sales.png)
- [week3_quarterly_sales.png](visualizations/week3_quarterly_sales.png)
- [week3_yearly_profit.png](visualizations/week3_yearly_profit.png)
- [week3_top_products.png](visualizations/week3_top_products.png)
- [week3_category_sales.png](visualizations/week3_category_sales.png)
- [week3_regional_sales.png](visualizations/week3_regional_sales.png)
- [week3_seasonality.png](visualizations/week3_seasonality.png)
- [week3_trend_visualizations.png](visualizations/week3_trend_visualizations.png) — Earlier supporting trend visualization.

Date coverage outputs:

- [Day_11_Daily_Date_Coverage.csv](visualizations/Day_11_Daily_Date_Coverage.csv)
- [Day_11_Reporting_Period_Coverage.csv](visualizations/Day_11_Reporting_Period_Coverage.csv)
- [Day_11_Date_Coverage_Summary.csv](visualizations/Day_11_Date_Coverage_Summary.csv)
- [Day_11_Monthly_Date_Coverage.png](visualizations/Day_11_Monthly_Date_Coverage.png)

Unusual transaction outputs:

- [Day_12_Negative_Value_Analysis.csv](visualizations/Day_12_Negative_Value_Analysis.csv)
- [Day_12_IQR_Outlier_Analysis.csv](visualizations/Day_12_IQR_Outlier_Analysis.csv)
- [Day_12_Unusual_Transactions.csv](visualizations/Day_12_Unusual_Transactions.csv)
- [Day_12_Unusual_Transaction_Summary.csv](visualizations/Day_12_Unusual_Transaction_Summary.csv)
- [Day_12_Unusual_Transaction_Analysis.png](visualizations/Day_12_Unusual_Transaction_Analysis.png)

## 8. Important business findings

- Through the December 5 cutoff, 2026 year-to-date sales were up **26.1%** and profit up **26.6%** compared with January 1–December 5, 2025.
- Q4-to-date sales were up **36.8%**, but profit was down **14.9%** versus the matching 2025 dates; investigate profitability rather than interpreting sales growth alone.
- Technology led category sales and profit. Furniture had a comparatively low **2.60%** margin; Tables, Bookcases, and Supplies showed cumulative losses.
- The West led regional sales and profit; Central had the lowest regional margin.
- Consumer was the largest segment by sales and profit.
- Historical monthly sales were strongest around September and November–December in the two complete interior years available. This is a seasonal hypothesis, not a proven recurring pattern.
- Negative-profit transactions are valid business observations unless independent evidence confirms a data error. Statistical outliers are review candidates, not automatically errors.

See [KEY_FINDINGS_.md](findings/KEY_FINDINGS_.md) for evidence and limitations, and [RECOMMENDATIONS_.md](recommendations/RECOMMENDATIONS_.md) for suggested actions.

## 9. Validation and interpretation notes

- The primary Week 3 notebook was executed; its final checks reconcile monthly, quarterly, and annual sales totals to the included source rows and confirm the last periods are marked partial.
- The trend script can regenerate the 12 CSV tables and seven primary trend charts with the cutoff argument above.
- The Day 11 report documents zero missing/invalid date values in the analyzed dataset and notes partial boundary months.
- The Day 12 report documents negative profits and statistical outliers as review evidence, not proof of data errors or fraud.
- Comparisons and findings are descriptive; they do not establish causes. Validate pricing, cost, discount, inventory, and regional context with business owners before acting.
- The Week 2 presentation workbook's date boundary differs from the processed dataset for some annual periods. Use the processed dataset and matching date ranges for Week 3 comparisons.
- The generated `scripts/__pycache__/` file, if present, is a Python runtime cache and not a deliverable.
