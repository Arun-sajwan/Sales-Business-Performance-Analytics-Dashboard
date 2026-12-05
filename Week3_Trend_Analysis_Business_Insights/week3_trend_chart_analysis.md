# Week 3 Trend Analysis — Chart and Results Notes

## Source, cutoff, and reproducibility

- Source: `data/processed/cleaned_superstore.csv`
- Inclusive Order Date cutoff: **2026-12-05**
- Source rows: 10,194; included rows: 9,842; excluded later-dated rows: 352.
- Included sales: **$2,262,295.06**; included profit: **$285,030.86**.
- Later-dated excluded rows represent **$64,239.29** sales and **$7,265.96** profit.
- Run `python Week3_Trend_Analysis_Business_Insights\scripts\week3_trend_analysis.py --as-of 2026-12-05` from the repository root to regenerate the tables and charts.

The script writes CSV tables to `findings/tables/` and PNG charts to `visualizations/`. The notebook `notebooks/Week3_Trend_Analysis.ipynb` presents the results and performs reconciliation checks. Year-over-year comparisons use matching calendar dates in the previous year. The last month, quarter, and year are marked partial where applicable.

## Monthly trends

- Sales peaked in November 2026 at **$118,454.51** in the included data.
- For the partial period December 1–5, 2026, sales were **$20,935.74**, compared with **$23,687.94** for December 1–5, 2025 (**−11.6%**).
- Profit peaked in December 2025 at **$17,926.30** among the available monthly totals.
- Profit was lowest in January 2024 at **−$3,189.80**.
- Month-to-month changes are volatile; do not infer a cause from this chart alone.

## Quarterly and annual trends

- The 2026 Q4-to-date period (October 1–December 5) produced **$222,865.03** sales and **$21,752.50** profit.
- Against October 1–December 5, 2025, Q4-to-date sales were up **36.8%**, while profit was down **14.9%**.
- 2026 year-to-date through December 5 sales were **$681,328.24** and profit **$88,660.39**. Against January 1–December 5, 2025, sales were up **26.1%** and profit up **26.6%**.
- The 2026 quarter and year figures are partial and must not be presented as complete-period totals.

## Product, category, regional, segment, and seasonal patterns

- Technology led category sales (**$825,213.98**) and profit (**$142,170.74**), with a 17.23% profit margin.
- Furniture generated **$730,930.35** sales but only **$18,987.08** profit (2.60% margin). Tables, Bookcases, and Supplies recorded negative cumulative profit.
- The West led regional sales (**$718,527.30**) and profit (**$107,344.92**). Central had the lowest regional profit margin (8.47%).
- Consumer was the largest customer segment by sales (**$1,131,748.10**) and profit (**$131,032.41**).
- The Canon imageCLASS 2200 Advanced Copier had the highest product sales (**$61,599.82**), across five orders. Product leaders should be assessed on both sales and profit.
- In the two complete interior years available (2024–2025), average monthly sales were highest in December (**$86,517.42**) and November (**$77,692.26**). This is a seasonal hypothesis, not proof of a recurring pattern.

## Reporting limitations

- Use the stated as-of date for current reporting; later-dated transactions are excluded rather than treated as actuals.
- The December 2026 month, Q4 2026, and year 2026 are partial as of the cutoff.
- Historical seasonality uses two complete interior years and should be validated against more years.
- Negative-profit records are valid observations unless independent evidence proves a data error.
- The analysis shows associations and totals, not causation.
