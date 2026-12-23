# Executive Overview dashboard

The interactive preview is available at [sales_business_performance_executive_overview.html](../dashboard_exports/sales_business_performance_executive_overview.html). It is generated from the transaction-level cleaned CSV and can be opened locally in a modern browser.

The final Power BI deliverable is [sales_business_performance_dashboard.pbix](sales_business_performance_dashboard.pbix), copied from the retained [powerBi Dashboard.pbix](powerBi%20Dashboard.pbix). It contains one Overview page and 12 visual definitions. Its archive integrity was checked, but the workbook was not opened or refreshed in Power BI Desktop in this environment.

## Final report and presentation

[Final analytical report (PDF)](../final_report/final_analytical_report.pdf) and [project presentation (PowerPoint)](../presentation/project_final_presentation.pptx) use the same reporting snapshot as the dashboard: Order Dates through December 7, 2026.

The [final analytical report](../final_report/final_analytical_report.pdf) and [project presentation](../presentation/project_final_presentation.pptx) use the same reporting snapshot. The HTML dashboard is a saved interactive artifact and does not depend on a live data connection. Dashboard totals were reconciled to the cleaned CSV; Power BI Desktop rendering and refresh validation remain outstanding. No Week 4-specific report/deck generator is included in the current repository.

## Recreate the page in Power BI Desktop

1. Import [cleaned_superstore.csv](../../data/processed/cleaned_superstore.csv) as the `Sales` table.
2. Set Order Date to Date, Sales and Profit to Currency/Decimal, Quantity to Whole Number, and IDs/categorical fields to Text.
3. Filter Order Date through December 7, 2026 for the report snapshot.
4. Create the date table using [Executive_Overview_Date_Table.dax](Executive_Overview_Date_Table.dax), relate `Date[Date]` to `Sales[Order Date]`, and mark `Date` as the date table.
5. Add measures from [Executive_Overview_Measures.dax](Executive_Overview_Measures.dax).
6. Add slicers for Order Date, Region, Category, Segment, and Ship Mode.
7. Add cards for Total Sales, Total Profit, Order Volume, Average Order Value, Profit Margin, and Revenue Growth.
8. Add monthly Sales/Profit line chart, regional sales chart, category sales/profit table, and a profitability table with conditional formatting.

The source dataset does not contain a sales-channel field. Use Ship Mode as the available shipping filter; do not label it as a sales channel.

The dashboard uses the available Ship Mode field rather than an unavailable sales-channel field. December 2026 is partial through December 7; comparisons in the report use matching prior-year dates.
