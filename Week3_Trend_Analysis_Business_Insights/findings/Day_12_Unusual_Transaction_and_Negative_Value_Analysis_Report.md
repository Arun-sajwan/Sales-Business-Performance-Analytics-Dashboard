# Day 12 — Unusual Transaction and Negative Value Analysis Report

## 1. Objective

Identify negative values, zero values, unusually large or small numerical values, statistical outliers, and potentially unusual transactions in the cleaned Superstore dataset.

The analysis focuses on Sales, Quantity, Discount, and Profit.

Negative-profit transactions and statistical outliers are treated as review candidates, not automatically as data errors or fraudulent activity.

## 2. Dataset Overview

| Metric | Result |
|---|---:|
| Total dataset rows | 10,194 |
| Total columns | 21 |
| Unique orders | 5,111 |
| Numerical fields analyzed | 4 |
| Source dataset | `data/processed/cleaned_superstore.csv` |

The original cleaned dataset was not modified.

## 3. Negative and Zero Value Analysis

| Metric | Negative rows | Zero rows | Positive rows |
|---|---:|---:|---:|
| Sales | 0 | 0 | 10,194 |
| Quantity | 0 | 0 | 10,194 |
| Discount | 0 | 4,925 | 5,269 |
| Profit | 1,901 | 65 | 8,228 |

### Key observations

- **Profit:** 1,901 rows have negative Profit, representing approximately 18.65% of all dataset rows.
- **Sales:** No negative or zero Sales values were found.
- **Quantity:** No negative or zero Quantity values were found.
- **Discount:** 4,925 rows have a zero discount. A zero discount is an observed value and is not automatically a missing value.
- **Profit:** 65 rows have exactly zero Profit.

Negative Profit indicates a loss on the corresponding dataset row. These records require business interpretation rather than automatic removal.

## 4. Interquartile Range (IQR) Outlier Analysis

The IQR method was applied independently to each numerical metric.

Formulas:

- IQR = Q3 − Q1
- Lower boundary = Q1 − (1.5 × IQR)
- Upper boundary = Q3 + (1.5 × IQR)

| Metric | Lower boundary | Upper boundary | Lower outliers | Upper outliers | Total outliers |
|---|---:|---:|---:|---:|---:|
| Sales | -271.2000 | 497.9200 | 0 | 1,183 | 1,183 |
| Quantity | -2.5000 | 9.5000 | 0 | 175 | 175 |
| Discount | -0.3000 | 0.5000 | 0 | 874 | 874 |
| Profit | -39.5449 | 70.6036 | 612 | 1,301 | 1,913 |

### Interpretation

- **Sales:** 1,183 rows exceed the upper IQR boundary of 497.92.
- **Quantity:** 175 rows exceed the upper boundary of 9.5. The observed maximum quantity is 14.
- **Discount:** 874 rows exceed the upper boundary of 0.5, corresponding to discounts greater than 50%.
- **Profit:** 1,913 rows fall outside the IQR boundaries. This includes 612 lower outliers and 1,301 upper outliers.

IQR outliers are statistical observations, not necessarily invalid transactions.

## 5. High-Sales Transaction Analysis

The 95th percentile of Sales was used as the threshold for identifying high-sales records.

| Metric | Result |
|---|---:|
| 95th percentile Sales threshold | 943.5351 |
| High-sales rows | 510 |
| Negative-profit rows | 1,901 |
| High-sales rows with negative Profit | 89 |

There are 89 high-sales records that also have negative Profit.

These transactions are useful candidates for reviewing discounting decisions, product costs, pricing, and profitability.

The presence of a high Sales value does not guarantee that a transaction is profitable.

## 6. Unusual Transaction Identification

The analysis flags transactions using the following conditions:

1. Negative Profit.
2. Negative Sales.
3. Nonpositive Quantity.
4. Discount above 50%.
5. Sales above the 95th percentile.
6. High Sales combined with negative Profit.
7. Sales outside the IQR boundaries.
8. Quantity outside the IQR boundaries.
9. Discount outside the IQR boundaries.
10. Profit outside the IQR boundaries.

The number of flags is counted for each row. A row is classified as unusual when at least one flag is true.

| Metric | Result |
|---|---:|
| Unusual transaction rows | 3,469 |
| Percentage of dataset rows | 34.03% |

A transaction may satisfy multiple conditions. Therefore, the number of unusual transaction rows is the count of unique flagged rows, not the sum of all individual flag counts.

### Examples of unusual transactions

The script identified records involving products such as:

- Cubify CubeX 3D Printer Double Head Print.
- GBC DocuBind P400 Electric Binding System.
- Lexmark MX611dhe Monochrome Laser Printer.
- Ibico EPK-21 Electric Binding System.

Some examples combine high discounts, high Sales, and substantial negative Profit.

These examples should be investigated in the context of their product costs and commercial circumstances.

## 7. Business Insights

### Insight 1 — Loss-making transactions deserve attention

A total of 1,901 rows have negative Profit. This represents a substantial group of records for profitability investigation.

### Insight 2 — High discounts are associated with review candidates

There are 874 records with discounts above 50%. Reviewing discounting practices alongside Profit can help identify potentially unprofitable transactions.

This analysis does not establish that discounts caused the losses.

### Insight 3 — High Sales do not always mean high Profit

There are 89 high-sales rows with negative Profit. Revenue and profitability should therefore be evaluated separately.

### Insight 4 — Statistical outliers highlight unusual business activity

Sales, Quantity, Discount, and Profit contain values outside their respective IQR boundaries. These records may represent exceptional business activity and should be reviewed before any treatment decision.

### Insight 5 — Unusual transactions require contextual investigation

A total of 3,469 rows meet at least one unusual-transaction condition. This is a screening result, not a count of confirmed errors or fraudulent transactions.

## 8. Recommendations

1. Review transactions with the largest negative Profit values.
2. Investigate high-discount transactions and compare their profitability.
3. Examine high-sales transactions with negative Profit.
4. Review unusually high quantities and sales values against product and order context.
5. Compare loss-making transactions across product categories and sub-categories in subsequent business analysis.
6. Preserve valid outliers unless independent evidence establishes a data-quality issue.
7. Do not classify unusual transactions as fraud without additional evidence.

## 9. Limitations

- Negative Profit is not automatically an error.
- IQR boundaries are statistical thresholds and do not represent business-defined limits.
- High discounts may be commercially legitimate.
- The analysis does not independently verify product costs, supplier charges, or transaction intent.
- Multiple unusual conditions may apply to the same transaction.
- The analysis identifies records for further review; it does not establish causation or fraud.

## 10. Deliverables

| Deliverable | File |
|---|---|
| Reproducible analysis script | `scripts/day_12_unusual_transaction_analysis.py` |
| Executed Jupyter notebook | `notebooks/Day_12_Unusual_Transaction_and_Negative_Value_Analysis.ipynb` |
| Negative value analysis | `visualizations/Day_12_Negative_Value_Analysis.csv` |
| IQR outlier analysis | `visualizations/Day_12_IQR_Outlier_Analysis.csv` |
| Unusual transaction records | `visualizations/Day_12_Unusual_Transactions.csv` |
| Unusual transaction summary | `visualizations/Day_12_Unusual_Transaction_Summary.csv` |
| Analysis chart | `visualizations/Day_12_Unusual_Transaction_Analysis.png` |

## 11. Validation Summary

The reproducible script completed all six validation checks:

| Validation | Result |
|---|---|
| Dataset row count matches expected count | PASS |
| Negative Profit count reconciles | PASS |
| IQR outlier counts reconcile | PASS |
| Unusual rows have at least one flag | PASS |
| Unusual rows are a subset of source records | PASS |
| High-sales loss count reconciles | PASS |

The executed notebook also passed its validation:

- 10 code cells executed.
- Zero execution errors.
- Negative and zero counts matched the script.
- IQR outlier counts matched the script.
- Unusual transaction count matched the script.
- Final notebook validation passed.

**Script validation: 6/6 PASS**

**Notebook validation: PASS**

## 12. Conclusion

Day 12 identified 1,901 negative-profit records, 4,145 metric-level IQR outlier observations across the four numerical fields (counting each metric separately), and 3,469 unique unusual transaction rows.

The analysis provides a reproducible screening process for identifying transactions that deserve additional business investigation.

The original cleaned dataset remains unchanged.
