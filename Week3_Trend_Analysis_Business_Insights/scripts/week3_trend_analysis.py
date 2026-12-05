"""Reproducible Week 3 trend analysis for the cleaned Superstore dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = ROOT / "data" / "processed" / "cleaned_superstore.csv"
OUTPUT_DIR = ROOT / "Week3_Trend_Analysis_Business_Insights"
VISUALIZATION_DIR = OUTPUT_DIR / "visualizations"
TABLE_DIR = OUTPUT_DIR / "findings" / "tables"
DEFAULT_AS_OF = "2026-12-05"
REQUIRED_COLUMNS = {
    "Order Date",
    "Order ID",
    "Sales",
    "Profit",
    "Category",
    "Sub-Category",
    "Product Name",
    "Region",
    "Segment",
}


def load_transactions(input_file: Path = INPUT_FILE) -> pd.DataFrame:
    """Load and validate transaction data without modifying the source file."""
    if not input_file.exists():
        raise FileNotFoundError(f"Dataset not found: {input_file}")

    data = pd.read_csv(input_file, dtype={"Postal Code": "string"})
    missing_columns = sorted(REQUIRED_COLUMNS.difference(data.columns))
    if missing_columns:
        raise ValueError(f"Required columns are missing: {missing_columns}")

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], format="%Y-%m-%d", errors="coerce"
    )
    if data["Order Date"].isna().any():
        raise ValueError("Order Date contains missing or invalid values.")

    for column in ("Sales", "Profit"):
        data[column] = pd.to_numeric(data[column], errors="coerce")
        if data[column].isna().any():
            raise ValueError(f"{column} contains missing or invalid values.")

    return data


def _growth(current: float, previous: float) -> float | None:
    if pd.isna(previous) or previous == 0:
        return None
    return (current / previous - 1) * 100


def _period_comparison(
    data: pd.DataFrame,
    start: pd.Timestamp,
    end: pd.Timestamp,
    cutoff: pd.Timestamp,
) -> tuple[float, float | None, float | None]:
    """Compare a period with the same calendar dates in the previous year."""
    effective_end = min(end, cutoff)
    if effective_end < start:
        return 0.0, None, None

    current = data.loc[
        data["Order Date"].between(start, effective_end), "Sales"
    ].sum()
    previous_start = start - pd.DateOffset(years=1)
    previous_end = effective_end - pd.DateOffset(years=1)
    previous = data.loc[
        data["Order Date"].between(previous_start, previous_end), "Sales"
    ].sum()
    comparable_previous = float(previous) if previous != 0 else None
    growth = (
        _growth(float(current), float(previous))
        if comparable_previous is not None
        else None
    )
    return float(current), comparable_previous, growth


def _period_table(
    data: pd.DataFrame,
    cutoff: pd.Timestamp,
    frequency: str,
    label: str,
) -> pd.DataFrame:
    grouped = (
        data.groupby(data["Order Date"].dt.to_period(frequency))
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_index()
    )
    records = []
    for period, row in grouped.iterrows():
        start = period.start_time.normalize()
        end = period.end_time.normalize()
        current, previous, growth = _period_comparison(
            data, start, end, cutoff
        )
        records.append(
            {
                label: str(period),
                "Period Start": start.date().isoformat(),
                "Period End (observed)": min(end, cutoff).date().isoformat(),
                "Sales": float(row["Sales"]),
                "Profit": float(row["Profit"]),
                "Orders": int(row["Orders"]),
                "Sales YoY Growth (%)": growth,
                "Comparable Prior-Year Sales": previous,
                "Coverage": "Partial" if end > cutoff else "Complete",
            }
        )
    return pd.DataFrame(records)


def _dimension_table(data: pd.DataFrame, column: str) -> pd.DataFrame:
    table = (
        data.groupby(column, dropna=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
        )
        .sort_values("Sales", ascending=False)
        .reset_index()
    )
    table["Profit Margin (%)"] = table["Profit"] / table["Sales"] * 100
    return table


def _save_chart(path: Path) -> None:
    plt.tight_layout()
    plt.savefig(path, dpi=160, bbox_inches="tight")
    plt.close()


def create_visualizations(
    tables: dict[str, pd.DataFrame], output_dir: Path = VISUALIZATION_DIR
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    monthly = tables["monthly"].copy()
    monthly["Period Start"] = pd.to_datetime(monthly["Period Start"])
    fig, axis = plt.subplots(figsize=(12, 5))
    axis.plot(monthly["Period Start"], monthly["Sales"], marker="o")
    axis.set(title="Monthly Sales Through 2026-12-05", xlabel="Order month", ylabel="Sales ($)")
    axis.grid(alpha=0.25)
    _save_chart(output_dir / "week3_monthly_sales.png")

    quarterly = tables["quarterly"].copy()
    fig, axis = plt.subplots(figsize=(12, 5))
    axis.bar(quarterly["Quarter"], quarterly["Sales"], color="#4472C4")
    axis.set(title="Quarterly Sales (Final Quarter Is Partial)", xlabel="Quarter", ylabel="Sales ($)")
    axis.tick_params(axis="x", rotation=45)
    axis.grid(axis="y", alpha=0.25)
    _save_chart(output_dir / "week3_quarterly_sales.png")

    annual = tables["annual"].copy()
    fig, axis = plt.subplots(figsize=(9, 5))
    axis.plot(annual["Year"].astype(str), annual["Profit"], marker="o", color="#70AD47")
    axis.set(title="Yearly Profit (2026 Through December 5)", xlabel="Year", ylabel="Profit ($)")
    axis.grid(alpha=0.25)
    _save_chart(output_dir / "week3_yearly_profit.png")

    products = tables["products"].head(10).sort_values("Sales")
    fig, axis = plt.subplots(figsize=(11, 6))
    axis.barh(products["Product Name"], products["Sales"], color="#5B9BD5")
    axis.set(title="Top 10 Products by Sales", xlabel="Sales ($)")
    axis.grid(axis="x", alpha=0.25)
    _save_chart(output_dir / "week3_top_products.png")

    category_trends = tables["category_yearly"].pivot(
        index="Year", columns="Category", values="Sales"
    )
    fig, axis = plt.subplots(figsize=(9, 5))
    category_trends.plot(ax=axis, marker="o")
    axis.set(
        title="Category Sales by Year (2026 Through December 5)",
        xlabel="Year",
        ylabel="Sales ($)",
    )
    axis.grid(alpha=0.25)
    _save_chart(output_dir / "week3_category_sales.png")

    region_trends = tables["regional_quarterly"].pivot(
        index="Quarter", columns="Region", values="Sales"
    )
    fig, axis = plt.subplots(figsize=(11, 5))
    region_trends.plot(ax=axis, marker="o")
    axis.set(
        title="Regional Sales by Quarter (2026 Q4 Through December 5)",
        xlabel="Quarter",
        ylabel="Sales ($)",
    )
    axis.tick_params(axis="x", rotation=45)
    axis.grid(alpha=0.25)
    _save_chart(output_dir / "week3_regional_sales.png")

    seasonality = tables["seasonality"]
    fig, axis = plt.subplots(figsize=(10, 5))
    axis.bar(seasonality["Month Name"], seasonality["Average Sales"], color="#ED7D31")
    axis.set(title="Average Monthly Sales (Complete Interior Years)", ylabel="Average sales ($)")
    axis.tick_params(axis="x", rotation=45)
    axis.grid(axis="y", alpha=0.25)
    _save_chart(output_dir / "week3_seasonality.png")


def analyze(
    data: pd.DataFrame, as_of: str = DEFAULT_AS_OF
) -> tuple[dict[str, pd.DataFrame], dict[str, int | float | str]]:
    cutoff = pd.Timestamp(as_of).normalize()
    latest_source_date = data["Order Date"].max().normalize()
    excluded = data.loc[data["Order Date"] > cutoff].copy()
    included = data.loc[data["Order Date"] <= cutoff].copy()
    if included.empty:
        raise ValueError(f"No transactions exist on or before {cutoff.date()}.")

    included["Year"] = included["Order Date"].dt.year
    included["Quarter"] = included["Order Date"].dt.to_period("Q").astype(str)
    included["Month"] = included["Order Date"].dt.to_period("M").astype(str)
    tables: dict[str, pd.DataFrame] = {
        "monthly": _period_table(included, cutoff, "M", "Month"),
        "quarterly": _period_table(included, cutoff, "Q", "Quarter"),
    }

    annual_rows = []
    for year, group in included.groupby("Year"):
        start = pd.Timestamp(year=int(year), month=1, day=1)
        end = pd.Timestamp(year=int(year), month=12, day=31)
        current, previous, growth = _period_comparison(included, start, end, cutoff)
        annual_rows.append(
            {
                "Year": int(year),
                "Sales": float(group["Sales"].sum()),
                "Profit": float(group["Profit"].sum()),
                "Orders": int(group["Order ID"].nunique()),
                "Sales YoY Growth (%)": growth,
                "Comparable Prior-Year Sales": previous,
                "Coverage": "Partial" if end > cutoff else "Complete",
            }
        )
    tables["annual"] = pd.DataFrame(annual_rows)

    tables["category"] = _dimension_table(included, "Category")
    tables["subcategory"] = _dimension_table(included, "Sub-Category")
    tables["regions"] = _dimension_table(included, "Region")
    tables["segments"] = _dimension_table(included, "Segment")
    tables["products"] = _dimension_table(included, "Product Name")

    included["Year"] = included["Order Date"].dt.year
    category_yearly = (
        included.groupby(["Year", "Category"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )
    tables["category_yearly"] = category_yearly

    regional_quarterly = (
        included.groupby(["Quarter", "Region"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    )
    tables["regional_quarterly"] = regional_quarterly

    first_year = int(included["Year"].min())
    complete_years = included.loc[
        included["Year"].gt(first_year) & included["Year"].lt(cutoff.year)
    ].copy()
    complete_years["Month Number"] = complete_years["Order Date"].dt.month
    seasonality = (
        complete_years.groupby(["Year", "Month Number"], as_index=False)
        .agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        .groupby("Month Number", as_index=False)
        .agg(
            **{
                "Average Sales": ("Sales", "mean"),
                "Average Profit": ("Profit", "mean"),
                "Years Included": ("Year", "nunique"),
            }
        )
    )
    seasonality["Month Name"] = pd.to_datetime(
        seasonality["Month Number"], format="%m"
    ).dt.month_name()
    tables["seasonality"] = seasonality

    summary = {
        "as_of_date": cutoff.date().isoformat(),
        "source_first_order_date": data["Order Date"].min().date().isoformat(),
        "source_last_order_date": latest_source_date.date().isoformat(),
        "source_rows": int(len(data)),
        "included_rows": int(len(included)),
        "excluded_future_rows": int(len(excluded)),
        "excluded_future_sales": float(excluded["Sales"].sum()),
        "excluded_future_profit": float(excluded["Profit"].sum()),
        "included_orders": int(included["Order ID"].nunique()),
        "included_sales": float(included["Sales"].sum()),
        "included_profit": float(included["Profit"].sum()),
    }
    return tables, summary


def write_outputs(
    tables: dict[str, pd.DataFrame],
    summary: dict[str, int | float | str],
    output_dir: Path = OUTPUT_DIR,
) -> None:
    table_dir = output_dir / "findings" / "tables"
    visualization_dir = output_dir / "visualizations"
    table_dir.mkdir(parents=True, exist_ok=True)
    visualization_dir.mkdir(parents=True, exist_ok=True)

    for name, table in tables.items():
        table.to_csv(table_dir / f"week3_{name}.csv", index=False)
    pd.DataFrame([summary]).to_csv(
        table_dir / "week3_analysis_summary.csv", index=False
    )
    create_visualizations(tables, visualization_dir)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=INPUT_FILE,
        help="Cleaned transaction CSV (defaults to the project dataset).",
    )
    parser.add_argument(
        "--as-of",
        default=DEFAULT_AS_OF,
        help="Inclusive reporting cutoff in YYYY-MM-DD format.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=OUTPUT_DIR,
        help="Week 3 output directory.",
    )
    args = parser.parse_args()

    source = load_transactions(args.input)
    tables, summary = analyze(source, args.as_of)
    write_outputs(tables, summary, args.output_dir)
    print(pd.Series(summary).to_string())
    print(f"\nOutputs written to: {args.output_dir}")


if __name__ == "__main__":
    main()
