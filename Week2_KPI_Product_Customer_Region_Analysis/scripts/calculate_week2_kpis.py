from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_FILE = PROJECT_ROOT / "data" / "processed" / "cleaned_superstore.csv"
OUTPUT_DIR = PROJECT_ROOT / "Week2_KPI_Product_Customer_Region_Analysis" / "kpi_tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def aggregate_dimension(data: pd.DataFrame, dimension: str) -> pd.DataFrame:
    result = (
        data.groupby(dimension, dropna=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Quantity_Sold=("Quantity", "sum"),
            Order_Volume=("Order ID", "nunique"),
        )
        .reset_index()
    )
    result["AOV"] = result["Total_Sales"] / result["Order_Volume"]
    result["Profit_Margin"] = result["Total_Profit"] / result["Total_Sales"]
    result["Sales_Rank"] = result["Total_Sales"].rank(method="dense", ascending=False).astype(int)
    result["Profit_Rank"] = result["Total_Profit"].rank(method="dense", ascending=False).astype(int)
    return result.sort_values(["Total_Sales", dimension], ascending=[False, True])


def calculate_growth(data: pd.DataFrame, dimension: str) -> pd.DataFrame:
    annual = (
        data.groupby(["Year", dimension], dropna=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Order_Volume=("Order ID", "nunique"),
        )
        .reset_index()
        .sort_values(["Year", dimension])
    )
    annual["AOV"] = annual["Total_Sales"] / annual["Order_Volume"]
    annual["Profit_Margin"] = annual["Total_Profit"] / annual["Total_Sales"]
    annual["Prior_Year_Sales"] = annual.groupby(dimension)["Total_Sales"].shift(1)
    annual["Revenue_Growth"] = (
        annual["Total_Sales"] - annual["Prior_Year_Sales"]
    ) / annual["Prior_Year_Sales"]
    annual["Prior_Year_Profit"] = annual.groupby(dimension)["Total_Profit"].shift(1)
    annual["Profit_Growth"] = (
        annual["Total_Profit"] - annual["Prior_Year_Profit"]
    ) / annual["Prior_Year_Profit"]
    return annual


def main() -> None:
    data = pd.read_csv(SOURCE_FILE)
    required = {
        "Order ID",
        "Order Date",
        "Customer ID",
        "Customer Name",
        "Segment",
        "Region",
        "Category",
        "Sub-Category",
        "Product Name",
        "Sales",
        "Quantity",
        "Profit",
    }
    missing = sorted(required.difference(data.columns))
    if missing:
        raise ValueError(f"Missing required source columns: {missing}")

    data["Order Date"] = pd.to_datetime(data["Order Date"], format="mixed", dayfirst=True)
    data["Year"] = data["Order Date"].dt.year
    data["Month"] = data["Order Date"].dt.month
    data["Month_Name"] = data["Order Date"].dt.strftime("%B")

    kpi_summary = pd.DataFrame(
        [
            {
                "KPI": "Total Sales",
                "Value": data["Sales"].sum(),
                "Calculation": "SUM(Sales)",
            },
            {
                "KPI": "Total Profit",
                "Value": data["Profit"].sum(),
                "Calculation": "SUM(Profit)",
            },
            {
                "KPI": "Order Volume",
                "Value": data["Order ID"].nunique(),
                "Calculation": "DISTINCTCOUNT(Order ID)",
            },
            {
                "KPI": "AOV",
                "Value": data["Sales"].sum() / data["Order ID"].nunique(),
                "Calculation": "Total Sales / DISTINCTCOUNT(Order ID)",
            },
            {
                "KPI": "Profit Margin",
                "Value": data["Profit"].sum() / data["Sales"].sum(),
                "Calculation": "Total Profit / Total Sales",
            },
            {
                "KPI": "Negative Profit Rows",
                "Value": int((data["Profit"] < 0).sum()),
                "Calculation": "COUNTROWS(Profit < 0)",
            },
        ]
    )

    annual = (
        data.groupby("Year")
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Order_Volume=("Order ID", "nunique"),
            Quantity_Sold=("Quantity", "sum"),
            Date_Coverage_Start=("Order Date", "min"),
            Date_Coverage_End=("Order Date", "max"),
        )
        .reset_index()
        .sort_values("Year")
    )
    annual["AOV"] = annual["Total_Sales"] / annual["Order_Volume"]
    annual["Profit_Margin"] = annual["Total_Profit"] / annual["Total_Sales"]
    annual["Prior_Year_Sales"] = annual["Total_Sales"].shift(1)
    annual["Revenue_Growth"] = (
        annual["Total_Sales"] - annual["Prior_Year_Sales"]
    ) / annual["Prior_Year_Sales"]
    annual["Prior_Year_Profit"] = annual["Total_Profit"].shift(1)
    annual["Profit_Growth"] = (
        annual["Total_Profit"] - annual["Prior_Year_Profit"]
    ) / annual["Prior_Year_Profit"]

    monthly = (
        data.groupby(["Year", "Month", "Month_Name"])
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Quantity_Sold=("Quantity", "sum"),
            Order_Volume=("Order ID", "nunique"),
        )
        .reset_index()
        .sort_values(["Year", "Month"])
    )
    monthly["AOV"] = monthly["Total_Sales"] / monthly["Order_Volume"]
    monthly["Profit_Margin"] = monthly["Total_Profit"] / monthly["Total_Sales"]

    product = aggregate_dimension(data, "Product Name")
    category = aggregate_dimension(data, "Category")
    subcategory = aggregate_dimension(data, "Sub-Category")
    region = aggregate_dimension(data, "Region")
    segment = aggregate_dimension(data, "Segment")
    customer = (
        data.groupby(["Customer ID", "Customer Name"], dropna=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Order_Volume=("Order ID", "nunique"),
        )
        .reset_index()
    )
    customer["AOV"] = customer["Total_Sales"] / customer["Order_Volume"]
    customer["Profit_Margin"] = customer["Total_Profit"] / customer["Total_Sales"]
    customer["Sales_Rank"] = customer["Total_Sales"].rank(method="dense", ascending=False).astype(int)
    customer["Profit_Rank"] = customer["Total_Profit"].rank(method="dense", ascending=False).astype(int)
    customer = customer.sort_values(["Total_Sales", "Customer Name"], ascending=[False, True])

    regional_growth = calculate_growth(data, "Region")
    segment_growth = calculate_growth(data, "Segment")

    with pd.ExcelWriter(
        OUTPUT_DIR / "week2_kpi_results.xlsx",
        engine="openpyxl",
        datetime_format="yyyy-mm-dd",
    ) as writer:
        kpi_summary.to_excel(writer, sheet_name="KPI Summary", index=False)
        annual.to_excel(writer, sheet_name="Annual KPIs", index=False)
        monthly.to_excel(writer, sheet_name="Monthly KPIs", index=False)
        product.to_excel(writer, sheet_name="Product Performance", index=False)
        category.to_excel(writer, sheet_name="Category Performance", index=False)
        subcategory.to_excel(writer, sheet_name="Sub-Category Performance", index=False)
        region.to_excel(writer, sheet_name="Regional Performance", index=False)
        segment.to_excel(writer, sheet_name="Segment Performance", index=False)
        customer.to_excel(writer, sheet_name="Customer Performance", index=False)
        regional_growth.to_excel(writer, sheet_name="Region Growth", index=False)
        segment_growth.to_excel(writer, sheet_name="Segment Growth", index=False)

    full_sales = float(data["Sales"].sum())
    full_profit = float(data["Profit"].sum())
    full_orders = int(data["Order ID"].nunique())
    if abs(full_sales - 2_326_534.3543) > 0.01:
        raise RuntimeError("Calculated full sales do not reconcile to the expected dataset total.")
    if abs(full_profit - 292_296.8146) > 0.01:
        raise RuntimeError("Calculated full profit does not reconcile to the expected dataset total.")
    if full_orders != 5_111:
        raise RuntimeError("Calculated distinct order count does not reconcile to the expected dataset total.")

    print(f"Source rows: {len(data):,}")
    print(f"Distinct orders: {full_orders:,}")
    print(f"Total sales: ${full_sales:,.2f}")
    print(f"Total profit: ${full_profit:,.2f}")
    print(f"Export directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
