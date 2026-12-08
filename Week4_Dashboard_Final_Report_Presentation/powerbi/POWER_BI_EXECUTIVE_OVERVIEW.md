# Executive Overview dashboard

The interactive preview is available at [sales_business_performance_executive_overview.html](../dashboard_exports/sales_business_performance_executive_overview.html). It is generated from the transaction-level cleaned CSV and can be opened locally in a modern browser.

## Rebuild the preview

From the repository root, run:

```powershell
python Week4_Dashboard_Final_Report_Presentation\powerbi\build_executive_overview.py
```

The generator reads `data\processed\cleaned_superstore.csv`, excludes dates after December 7, 2026, validates the necessary fields, omits customer names/IDs from the exported dashboard data, and writes a self-contained HTML dashboard.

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

The HTML preview is interactive, but is not a native `.pbix`. Power BI Desktop is required to assemble and save the native report.
