# Week 2 Final Documentation

## 1. Project Summary

This report summarizes the Week 2 work completed for the **Sales & Business Performance Analytics Dashboard** project. Week 2 calculates and validates core sales KPIs and analyzes performance across products, categories, customers, regions, discounts, orders, and shipping.

The analysis is based on the processed, order-item-level Superstore datasets:

- [cleaned_superstore.csv](../data/processed/cleaned_superstore.csv)
- [standardized_superstore.csv](../data/processed/standardized_superstore.csv)

The cleaned dataset contains 10,194 order-item records, 5,111 distinct orders, and 804 distinct customers. One row represents a product line within an order; it does not represent a complete order.

## 2. Objectives

Week 2 set out to:

1. Validate the structure and quality of the cleaned dataset.
2. Define and calculate defensible sales, profit, order, and margin KPIs.
3. Compare performance by category and sub-category.
4. Compare sales and profit across regions.
5. Examine order volume, product quantity, discounts, returns, and shipping.
6. Produce reusable tables, notebooks, charts, and presentation-ready summaries.
7. Document calculation grain and limitations for Week 3 and Week 4.

## 3. Source Data and Data Quality

### Dataset profile

| Metric | Result |
|---|---:|
| Order-item records | 10,194 |
| Distinct orders | 5,111 |
| Distinct customers | 804 |
| Distinct products | 1,862 |
| Columns | 21 |
| Missing cells | 0 |
| Duplicate full rows | 0 |
| Duplicate Row IDs | 0 |

The source and processed datasets reconcile exactly for Sales, Profit, Quantity, and Discount after applying a floating-point comparison tolerance of `1e-8`. All 10,194 source Row IDs are retained in the processed dataset.

The validation work confirmed:

- All Sales values are positive.
- All Quantity values are positive integers.
- Discount values range from 0% to 80%.
- Negative Profit values represent 1,901 loss-making order items and were retained.
- No invalid or reversed shipping dates were found.
- The category-to-sub-category hierarchy is complete and valid.
- Source-level customer, city, and postal-code anomalies were preserved because they also exist in the original data.

The negative-profit records are legitimate business observations, not automatic data-quality errors.

## 4. Week 2 KPIs

| KPI | Week 2 result | Formula |
|---|---:|---|
| Total Sales | $2,326,534.35 | Sum of Sales |
| Total Profit | $292,296.81 | Sum of Profit |
| Profit Margin | 12.56% | Total Profit / Total Sales × 100 |
| Distinct Orders | 5,111 | Distinct count of Order ID |
| Quantity Sold | 38,654 units | Sum of Quantity |
| Average Order Value | $455.20 | Total Sales / distinct Order ID |
| Distinct Customers | 804 | Distinct count of Customer ID |

### KPI calculation rules

- A row in the source represents an order item, not an order.
- Always use distinct `Order ID` values for order volume.
- Do not add order counts from regions, categories, or sub-categories to calculate a business-wide count.
- Do not calculate a profit margin by averaging row-level or dimension-level margins.
- Calculate margins from aggregated Profit divided by aggregated Sales.
- Calculate AOV from aggregated Sales divided by distinct valid Order IDs.
- Retain negative profits and other valid loss-making transactions unless a specific return or period filter excludes them.

The reusable calculation script is [calculate_week2_kpis.py](scripts/calculate_week2_kpis.py). It reads the [cleaned dataset](../data/processed/cleaned_superstore.csv), calculates the KPI and dimension tables, exports them to [week2_kpi_results.xlsx](kpi_tables/week2_kpi_results.xlsx), and checks the overall Sales, Profit, and distinct-order totals against the verified baseline.

## 5. Order and Quantity Findings

- 2,593 orders contain one item.
- 2,518 orders contain multiple items.
- The largest order contains 14 order-item records.
- Each order contains an average of approximately 1.99 item rows.
- Quantity per order item ranges from 1 to 14 units.
- Quantities of 2 and 3 are the most frequent.
- No zero or negative quantity values were found.

Order-level values reconcile with the order-item source:

| Measure | Order-item total | Order-level total |
|---|---:|---:|
| Sales | $2,326,534.35 | $2,326,534.35 |
| Profit | $292,296.81 | $292,296.81 |
| Quantity | 38,654 | 38,654 |

## 6. Discount Analysis

| Metric | Result |
|---|---:|
| Order items with no discount | 4,925 |
| Discounted order items | 5,269 |
| Discounted order-item share | 51.69% |
| Average discount | 15.54% |
| Maximum discount | 80% |

Aggregate Profit becomes negative at 30% and higher discount levels:

| Discount | Order items | Sales | Profit |
|---:|---:|---:|---:|
| 0% | 4,925 | $1,105,323.79 | $326,718.59 |
| 20% | 3,706 | $773,939.40 | $91,079.95 |
| 30% | 230 | $104,474.07 | -$10,513.45 |
| 40% | 207 | $116,497.76 | -$23,086.37 |
| 50% | 66 | $58,918.54 | -$20,506.43 |
| 70% | 424 | $40,805.27 | -$40,300.57 |
| 80% | 301 | $16,980.15 | -$30,565.27 |

This is a descriptive association. The analysis does not prove that discounts caused the losses; product, category, regional, and cost mix may also contribute.

## 7. Category and Product Performance

### Category summary

| Category | Sales | Profit | Quantity | Distinct Orders | Profit Margin |
|---|---:|---:|---:|---:|---:|
| Technology | $839,893.28 | $146,543.38 | 7,017 | 1,560 | 17.45% |
| Furniture | $754,747.76 | $19,730.00 | 8,369 | 1,819 | 2.61% |
| Office Supplies | $731,893.31 | $126,023.44 | 23,268 | 3,812 | 17.22% |

Key observations:

- Technology has the highest sales and profit.
- Office Supplies has the largest order volume and strong profitability.
- Furniture has high sales but the lowest profit margin.
- Technology and Office Supplies have margins above 17%.

### Highest-profit sub-categories

| Sub-category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Copiers | $150,745.29 | $56,093.94 | 37.21% |
| Phones | $331,842.64 | $45,050.83 | 13.58% |
| Accessories | $167,380.32 | $41,936.64 | 25.05% |
| Paper | $79,540.54 | $34,511.51 | 43.39% |
| Binders | $207,354.88 | $31,426.10 | 15.16% |

### Loss-making sub-categories

| Sub-category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Tables | $208,020.18 | -$17,753.21 | -8.53% |
| Bookcases | $115,361.20 | -$3,632.07 | -3.15% |
| Supplies | $46,725.50 | -$1,171.39 | -2.51% |

These loss-making sub-categories should remain visible in analyses and dashboards rather than being removed or filtered as suspected data errors.

## 8. Regional Performance

| Region | Sales | Profit | Quantity | Distinct Orders | Profit Margin |
|---|---:|---:|---:|---:|---:|
| West | $739,813.61 | $110,798.82 | 12,466 | 1,635 | 14.98% |
| East | $691,828.17 | $94,883.26 | 11,159 | 1,475 | 13.71% |
| Central | $503,170.67 | $39,865.31 | 8,820 | 1,179 | 7.92% |
| South | $391,721.91 | $46,749.43 | 6,209 | 822 | 11.93% |

Regional findings:

- The West has the highest Sales, Profit, and profit margin.
- The East is the second-highest region for Sales and has a strong margin.
- Central has the lowest profit margin at 7.92%.
- South has lower Sales and order volume but a better margin than Central.

## 9. Customer Segment Performance

| Segment | Sales | Profit | Distinct Orders | Profit Margin |
|---|---:|---:|---:|---:|
| Consumer | $1,170,659.79 | $136,371.45 | 2,628 | 11.65% |
| Corporate | $715,806.13 | $94,249.64 | 1,552 | 13.17% |
| Home Office | $440,068.43 | $61,675.73 | 931 | 14.02% |

Consumer contributes the largest Sales, Profit, and order volume. Home Office has the highest profit margin of the three segments. The generated workbook also provides annual revenue and profit growth by segment and region; interpret those comparisons in light of the date-coverage limitation in Section 12.

## 10. Customer and Return Findings

The dataset contains 804 distinct customers and 296 returned orders are recorded in the Returns sheet of the original [Superstore source workbook](../data/raw/sample_-_superstore_day1.xls).

| Metric | Result |
|---|---:|
| Unique orders | 5,111 |
| Returned orders | 296 |
| Orders without a matching return record | 4,815 |
| Return rate | 5.79% |

All 296 return Order IDs match the cleaned Orders dataset. Customer analysis should use the distinct customer and order grain so that order-item rows are not counted as customers or orders.

The cleaned 21-column dataset does not contain return fields. Therefore, return status in analysis must be added through a validated Order ID join with the Returns sheet or clearly labeled as unavailable.

## 11. Shipping Analysis

| Ship Mode | Sales | Profit | Quantity | Distinct Orders | Profit Margin |
|---|---:|---:|---:|---:|---:|
| Standard Class | $1,378,840.55 | $168,161.21 | 23,409 | 3,068 | 12.20% |
| Second Class | $466,671.11 | $58,962.13 | 7,546 | 982 | 12.63% |
| First Class | $351,750.74 | $49,012.72 | 5,724 | 795 | 13.93% |
| Same Day | $129,271.96 | $16,160.75 | 1,975 | 266 | 12.50% |

Shipping duration ranges from 0 to 11 days. All dates are parseable, and no ship date occurs before its order date.

## 12. Annual and Date-Coverage Findings

The annual workbook is useful for trend analysis, but date coverage must be stated consistently.

| Year | Sales | Profit | Distinct Orders | Records | Profit Margin |
|---|---:|---:|---:|---:|---:|
| 2023 | $494,040.21 | $51,684.30 | 995 | 2,051 | 10.46% |
| 2024 | $472,993.03 | $62,020.97 | 1,053 | 2,130 | 13.11% |
| 2025 | $613,933.58 | $82,665.20 | 1,340 | 2,634 | 13.46% |
| 2026 | $745,567.53 | $95,926.35 | 1,723 | 3,379 | 12.87% |

The workbook stops at 30 December for 2023–2025, while the processed data contains additional 31 December records. The reusable script calculates annual growth from each calendar year's available records; it does not align the date ranges between years. Therefore, a date-specific 2026 versus 2025 comparison should be labeled as incomplete unless the same date range is used for both periods. Treat annual, regional, and segment growth as provisional until equal-period comparisons are calculated.

The source contains 524 order-item rows dated after 26 November 2026. These rows represent 260 orders, $100,843.40 in sales, and $9,745.35 in profit. As of the project review date (29 November 2026), some source records are future-dated. Week 3 and Week 4 must confirm whether these are valid future or planned records or should be excluded from current-performance reporting.

## 13. Deliverables

### Documentation

- [Week 2 integration notes](week2_integration_notes_Report.md)
- [Day 6 dataset and order-level report](reports/Day_6_Cleaned_Dataset_Verification_and_Order_Level_Structure_Report.md)
- [Day 7 quantity, discount, and return report](reports/Day_7_Order_Quantity_Discount_and_Returns_Analysis_Report.md)
- [Day 8 numerical and missing-value report](reports/Day_8_Numerical_Fields_and_Missing_Values_Validation_Report.md)
- [Day 9 source reconciliation report](reports/Day_9_Source_and_Processed_Dataset_Reconciliation_Report.md)
- [Day 10 final data validation report](reports/Day_10_Final_Supporting_Data_Validation_Report.md)
- [Reusable Week 2 KPI calculation script](scripts/calculate_week2_kpis.py)

### Notebooks

- [Final KPI calculation](notebooks/Final_KPI_Calculation.ipynb)
- [Profit margin analysis](notebooks/Profit%20Margin%20Analysis.ipynb)
- [Validation analysis](notebooks/Validation%20analysis.ipynb)
- Day 6 through Day 10 supporting notebooks are stored under [notebooks](notebooks).

### Tables and workbooks

- [Generated Week 2 KPI results](kpi_tables/week2_kpi_results.xlsx) — KPI summary; annual and monthly KPIs; product, category, sub-category, regional, segment, and customer performance; and region and segment growth.
- [Final KPI Workbook](kpi_tables/Final%20KPI%20Workbook.xlsx)
- [Dashboard data workbook](Dashbord_data_.xlsx)
- [Order, quantity, AOV analysis](kpi_tables/Order%20Volume%20AOV%20Analysis.xlsx)
- [Profit margin and growth analysis](kpi_tables/Profit%20Margin%20Growth%20Analysis%20.xlsx)
- [Validation analysis workbook](kpi_tables/Validation%20Analysis%20.xlsx)
- [KPI definitions workbook](kpi_tables/kpi_definitions_.xlsx)

To regenerate the KPI results workbook from the repository root, run:

```bash
python Week2_KPI_Product_Customer_Region_Analysis/scripts/calculate_week2_kpis.py
```

The script was run successfully and its overall Sales, Profit, and distinct-order checks passed. It requires `pandas` and `openpyxl`.

### Visuals

Week 2 figures are available in [figures](figures), including:

- Monthly sales and profit trends.
- Annual revenue and profit comparisons.
- Regional sales and profit.
- Sales by product category.
- Total sales and profit comparisons.
- Yearly profit margin.

## 14. Dashboard Integration Rules

The dashboard and later analysis should use one transaction-level source for all measures:

- Date range
- Region
- Customer segment
- Category
- Sub-category
- Product
- Customer
- Discount band
- Ship mode

Every visual should respond to the same slicers and use calculation measures rather than sums of pre-aggregated workbook values.

Recommended dashboard measures:

- Total Sales
- Total Profit
- Distinct Order Volume
- Quantity Sold
- Average Order Value
- Profit Margin
- Sales Growth
- Profit Growth
- Return Rate

For growth visuals, compare identical date ranges or clearly disclose the partial-period nature of the comparison.

## 15. Known Limitations

- The data is descriptive and does not establish causation.
- The cleaned dataset does not contain cost or a return-status field.
- Product and discount profitability may be affected by unobserved cost mix.
- Customer, city, and postal-code source inconsistencies are retained and documented.
- Annual and comparative totals may differ if date filters exclude 31 December.
- Annual growth produced by the reusable script compares available calendar-year totals and does not enforce matching date coverage; validate equal periods before interpreting or publishing growth.
- Records dated after 26 November 2026 require a valid future-date policy.
- The workbook's presentation totals should be reconciled to the transaction-level processed CSV before publication.

## 16. Week 3 and Week 4 Handover

Week 3 should use the Week 2 KPI grain to:

- Analyze monthly and yearly trends.
- Investigate category and regional changes.
- Compare customer segments and concentration.
- Examine discount and return effects.
- Identify seasonal patterns and future-date anomalies.
- Recalculate regional and segment growth on equivalent date ranges before drawing conclusions.
- Document evidence-based recommendations.

Week 4 should use the validated measures to:

- Build and test a consistent interactive dashboard.
- Reconcile dashboard totals with the processed source.
- Provide equal-date comparisons.
- Label partial periods and future-dated records.
- Prepare the final report and presentation from the validated results.