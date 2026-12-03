# Week 3 Trend Chart Analysis

## Source and coverage

The charts use `data/processed/cleaned_superstore.csv`.

- Coverage: 2023-01-03 to 2026-12-30
- Monthly periods: 48
- Quarterly periods: 16
- Source contains 524 order-item rows dated after 26 November 2026. These records should be confirmed or excluded before reporting final current-period performance.

## Monthly sales trend

- Monthly sales peaked in November 2026 at **$118,454.51**.
- Monthly sales were lowest in February 2023 at **$4,519.89**.
- The chart shows substantial month-to-month variation rather than a stable sales pattern.
- December 2026 should be treated cautiously because the available data includes a partial and potentially future-dated reporting period.

## Monthly profit trend

- Monthly profit peaked in December 2025 at **$17,926.30**.
- Monthly profit was lowest in January 2024 at **$-3,189.80**.
- Profit volatility is material and does not necessarily move in the same direction as sales every month.
- Loss-making months or months with low profit require further investigation rather than a causal claim.

## Quarterly sales comparison

- The highest-quarter sales result was 2026Q4 at **$287,104.32**.
- The lowest-quarter sales result was 2024Q1 at **$70,391.95**.
- 2026 Q4 is partial and is not directly comparable with completed quarters.
- Quarter-over-quarter growth in the workbook is descriptive; only compare quarters with matching coverage.

## Reporting limitations

- Do not publish 2026 year-to-date or 2026 Q4 totals until future-dated records are confirmed.
- Use matching date ranges for growth comparisons.
- The dataset contains negative-profit transactions that remain valid business observations.
- The charts should be refreshed with a final approved date filter before the dashboard handoff.
