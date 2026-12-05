from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = ROOT / "data" / "processed" / "cleaned_superstore.csv"
OUTPUT_DIR = ROOT / "Week3_Trend_Analysis_Business_Insights" / "visualizations"

METRICS = ["Sales", "Quantity", "Discount", "Profit"]
IDENTIFIERS = [
    "Row ID", "Order ID", "Order Date", "Customer ID",
    "Product ID", "Product Name", "Category", "Sub-Category",
]


def load_data():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE, dtype={"Postal Code": "string"})

    required = IDENTIFIERS + METRICS
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Required columns are missing: {missing}")

    if df.empty:
        raise ValueError("Input dataset is empty.")

    for col in METRICS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[METRICS].isna().any().any():
        raise ValueError("Missing or non-numeric values found in metric columns.")

    return df


def analyze_negative_values(df):
    rows = []

    for col in METRICS:
        negative = int((df[col] < 0).sum())
        zero = int((df[col] == 0).sum())
        positive = int((df[col] > 0).sum())

        rows.append({
            "metric": col,
            "total_rows": len(df),
            "negative_count": negative,
            "negative_percentage": negative / len(df) * 100,
            "zero_count": zero,
            "zero_percentage": zero / len(df) * 100,
            "positive_count": positive,
            "positive_percentage": positive / len(df) * 100,
            "minimum": df[col].min(),
            "maximum": df[col].max(),
        })

    return pd.DataFrame(rows)


def analyze_iqr_outliers(df):
    rows = []

    for col in METRICS:
        q1 = df[col].quantile(0.25)
        median = df[col].median()
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        lower_count = int((df[col] < lower).sum())
        upper_count = int((df[col] > upper).sum())
        total_count = lower_count + upper_count

        rows.append({
            "metric": col,
            "q1": q1,
            "median": median,
            "q3": q3,
            "iqr": iqr,
            "lower_boundary": lower,
            "upper_boundary": upper,
            "lower_outlier_count": lower_count,
            "upper_outlier_count": upper_count,
            "total_outlier_count": total_count,
            "outlier_percentage": total_count / len(df) * 100,
        })

    return pd.DataFrame(rows)


def identify_unusual_transactions(df, iqr_table):
    result = df[IDENTIFIERS + METRICS].copy()

    result["negative_profit"] = result["Profit"] < 0
    result["negative_sales"] = result["Sales"] < 0
    result["nonpositive_quantity"] = result["Quantity"] <= 0
    result["discount_above_50_percent"] = result["Discount"] > 0.5
    result["high_sales_95th_percentile"] = (
        result["Sales"] >= df["Sales"].quantile(0.95)
    )
    result["high_sales_negative_profit"] = (
        result["high_sales_95th_percentile"] & result["negative_profit"]
    )

    for _, row in iqr_table.iterrows():
        col = row["metric"]
        result[f"{col.lower()}_iqr_outlier"] = (
            (result[col] < row["lower_boundary"]) |
            (result[col] > row["upper_boundary"])
        )

    flag_columns = [
        col for col in result.columns
        if col.endswith("_outlier")
    ] + [
        "negative_profit",
        "negative_sales",
        "nonpositive_quantity",
        "discount_above_50_percent",
        "high_sales_95th_percentile",
        "high_sales_negative_profit",
    ]

    result["unusual_flag_count"] = result[flag_columns].sum(axis=1)
    result["unusual_transaction"] = result["unusual_flag_count"] > 0

    unusual = result[result["unusual_transaction"]].copy()
    unusual = unusual.sort_values(
        ["unusual_flag_count", "Profit"],
        ascending=[False, True],
    )

    return result, unusual


def create_summary(df, negative_table, iqr_table, all_flags, unusual):
    sales_threshold = df["Sales"].quantile(0.95)

    rows = [
        ("total_dataset_rows", len(df)),
        ("unique_orders", df["Order ID"].nunique()),
        ("negative_profit_rows", int((df["Profit"] < 0).sum())),
        ("negative_sales_rows", int((df["Sales"] < 0).sum())),
        ("nonpositive_quantity_rows", int((df["Quantity"] <= 0).sum())),
        ("zero_profit_rows", int((df["Profit"] == 0).sum())),
        ("zero_discount_rows", int((df["Discount"] == 0).sum())),
        ("discount_above_50_percent_rows", int((df["Discount"] > 0.5).sum())),
        ("sales_95th_percentile_threshold", sales_threshold),
        (
            "high_sales_negative_profit_rows",
            int(all_flags["high_sales_negative_profit"].sum()),
        ),
        ("unusual_transaction_rows", len(unusual)),
        (
            "unusual_transaction_percentage",
            len(unusual) / len(df) * 100,
        ),
    ]

    summary = pd.DataFrame(rows, columns=["metric", "value"])

    for _, row in iqr_table.iterrows():
        summary = pd.concat([
            summary,
            pd.DataFrame([{
                "metric": f"{row['metric'].lower()}_iqr_outlier_rows",
                "value": row["total_outlier_count"],
            }]),
        ], ignore_index=True)

    return summary


def create_chart(negative_table, iqr_table):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    axes[0].bar(
        negative_table["metric"],
        negative_table["negative_count"],
    )
    axes[0].set_title("Negative Values by Metric")
    axes[0].set_xlabel("Metric")
    axes[0].set_ylabel("Transaction rows")
    axes[0].grid(axis="y", alpha=0.3)

    axes[1].bar(
        iqr_table["metric"],
        iqr_table["total_outlier_count"],
    )
    axes[1].set_title("IQR Statistical Outliers by Metric")
    axes[1].set_xlabel("Metric")
    axes[1].set_ylabel("Outlier rows")
    axes[1].grid(axis="y", alpha=0.3)

    fig.suptitle("Day 12 — Unusual Transactions and Negative Values")
    fig.tight_layout()

    chart_path = OUTPUT_DIR / "Day_12_Unusual_Transaction_Analysis.png"
    fig.savefig(chart_path, dpi=160, bbox_inches="tight")
    plt.close(fig)

    return chart_path


def validate_outputs(df, negative_table, iqr_table, all_flags, unusual):
    checks = {
        "dataset_rows_match": len(df) == 10194,
        "negative_profit_reconciles": (
            int((df["Profit"] < 0).sum()) ==
            int(negative_table.loc[
                negative_table["metric"] == "Profit",
                "negative_count",
            ].iloc[0])
        ),
        "iqr_counts_reconcile": all(
            int(row["total_outlier_count"]) ==
            int(
                ((df[row["metric"]] < row["lower_boundary"]) |
                 (df[row["metric"]] > row["upper_boundary"])).sum()
            )
            for _, row in iqr_table.iterrows()
        ),
        "unusual_rows_have_flags": bool(
            unusual["unusual_flag_count"].gt(0).all()
        ),
        "unusual_rows_are_subset": len(unusual) <= len(df),
        "high_sales_loss_reconciles": (
            int(all_flags["high_sales_negative_profit"].sum()) ==
            int((
                (df["Sales"] >= df["Sales"].quantile(0.95)) &
                (df["Profit"] < 0)
            ).sum())
        ),
    }

    print("\nVALIDATION CHECKS")
    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    if not all(checks.values()):
        raise AssertionError("One or more Day 12 validation checks failed.")

    print(f"Validation result: {sum(checks.values())}/{len(checks)} PASS")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = load_data()

    negative_table = analyze_negative_values(df)
    iqr_table = analyze_iqr_outliers(df)
    all_flags, unusual = identify_unusual_transactions(df, iqr_table)

    summary = create_summary(
        df, negative_table, iqr_table, all_flags, unusual
    )

    negative_path = OUTPUT_DIR / "Day_12_Negative_Value_Analysis.csv"
    iqr_path = OUTPUT_DIR / "Day_12_IQR_Outlier_Analysis.csv"
    unusual_path = OUTPUT_DIR / "Day_12_Unusual_Transactions.csv"
    summary_path = OUTPUT_DIR / "Day_12_Unusual_Transaction_Summary.csv"

    negative_table.to_csv(negative_path, index=False)
    iqr_table.to_csv(iqr_path, index=False)
    unusual.to_csv(unusual_path, index=False)
    summary.to_csv(summary_path, index=False)

    chart_path = create_chart(negative_table, iqr_table)

    print("=" * 80)
    print("DAY 12 — UNUSUAL TRANSACTION AND NEGATIVE VALUE ANALYSIS")
    print("=" * 80)
    print("Dataset shape:", df.shape)
    print("Unique orders:", df["Order ID"].nunique())

    print("\nNEGATIVE VALUE ANALYSIS")
    print(negative_table.round(4).to_string(index=False))

    print("\nIQR OUTLIER ANALYSIS")
    print(iqr_table.round(4).to_string(index=False))

    print("\nUNUSUAL TRANSACTION SUMMARY")
    print(summary.to_string(index=False))

    print("\nUNUSUAL TRANSACTION ROWS:", len(unusual))
    print("\nTOP 10 UNUSUAL TRANSACTIONS")
    print(
        unusual[
            ["Order ID", "Product Name", "Sales", "Quantity",
             "Discount", "Profit", "unusual_flag_count"]
        ].head(10).to_string(index=False)
    )

    validate_outputs(df, negative_table, iqr_table, all_flags, unusual)

    print("\nOUTPUT FILES")
    for path in [
        negative_path, iqr_path, unusual_path, summary_path, chart_path
    ]:
        print(f"{path.relative_to(ROOT)} ({path.stat().st_size:,} bytes)")

    print("\nINTERPRETATION")
    print(
        "Statistical outliers and negative-profit transactions are review "
        "candidates, not automatically data errors or fraudulent activity. "
        "The source dataset has not been modified."
    )
    print("=" * 80)


if __name__ == "__main__":
    main()
