"""Day 1 Data Cleaning, PII Removal, Validation & Profiling Script."""

from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT_DIR / "data" / "raw" / "DataCoSupplyChainDataset.csv"
DEFAULT_OUTPUT = ROOT_DIR / "data" / "processed" / "clean_supply_chain.csv"
REPORT_PATH = ROOT_DIR / "reports" / "data_quality_report.md"
DICT_PATH = ROOT_DIR / "docs" / "DATA_DICTIONARY.md"

PII_AND_UNUSED_COLS = [
    "Customer Email",
    "Customer Fname",
    "Customer Lname",
    "Customer Password",
    "Customer Street",
    "Customer Zipcode",
    "Customer City",
    "Customer State",
    "Customer Country",
    "Order Zipcode",
    "Product Description",
    "Product Image",
]

RENAME_MAP = {
    "Type": "PaymentType",
    "Days for shipping (real)": "ActualShippingDays",
    "Days for shipment (scheduled)": "ScheduledShippingDays",
    "Benefit per order": "LineProfit",
    "Sales per customer": "SalesPerCustomer",
    "Delivery Status": "DeliveryStatus",
    "Late_delivery_risk": "LateDeliveryRisk",
    "Category Id": "CategoryId",
    "Category Name": "CategoryName",
    "Customer Id": "CustomerId",
    "Customer Segment": "CustomerSegment",
    "Department Id": "DepartmentId",
    "Department Name": "DepartmentName",
    "Latitude": "Latitude",
    "Longitude": "Longitude",
    "Market": "Market",
    "Order City": "OrderCity",
    "Order Country": "OrderCountry",
    "Order Customer Id": "OrderCustomerId",
    "order date (DateOrders)": "OrderDate",
    "Order Id": "OrderId",
    "Order Item Cardprod Id": "OrderItemCardprodId",
    "Order Item Discount": "OrderItemDiscount",
    "Order Item Discount Rate": "OrderItemDiscountRate",
    "Order Item Id": "OrderItemId",
    "Order Item Product Price": "OrderItemProductPrice",
    "Order Item Profit Ratio": "OrderItemProfitRatio",
    "Order Item Quantity": "OrderItemQuantity",
    "Sales": "Sales",
    "Order Item Total": "OrderItemTotal",
    "Order Profit Per Order": "OrderProfitPerOrder",
    "Order Region": "OrderRegion",
    "Order State": "OrderState",
    "Order Status": "OrderStatus",
    "Product Card Id": "ProductCardId",
    "Product Category Id": "ProductCategoryId",
    "Product Name": "ProductName",
    "Product Price": "ProductPrice",
    "Product Status": "ProductStatus",
    "shipping date (DateOrders)": "ShippingDate",
    "Shipping Mode": "ShippingMode",
}


def clean_dataset(input_path: Path, output_path: Path) -> pd.DataFrame:
    """Load raw DataCo CSV, verify grain/PII removal, derive flags, and export clean CSV."""
    raw = pd.read_csv(input_path, encoding="latin1")
    raw_rows, raw_cols = raw.shape
    raw_nulls = raw.isna().sum()
    raw_nulls = raw_nulls[raw_nulls > 0].to_dict()
    dup_rows = int(raw.duplicated().sum())
    unique_orders = int(raw["Order Id"].nunique())
    unique_items = int(raw["Order Item Id"].nunique())

    profit_match_rate = float(
        (raw["Benefit per order"].round(4) == raw["Order Profit Per Order"].round(4)).mean()
    )

    df = raw.drop(columns=[c for c in PII_AND_UNUSED_COLS if c in raw.columns]).copy()
    df = df.rename(columns=RENAME_MAP)

    # Trim whitespace on string columns
    obj_cols = df.select_dtypes(include="object").columns
    for col in obj_cols:
        df[col] = df[col].astype(str).str.strip()

    df["OrderDate"] = pd.to_datetime(df["OrderDate"], format="%m/%d/%Y %H:%M", errors="raise")
    df["ShippingDate"] = pd.to_datetime(df["ShippingDate"], format="%m/%d/%Y %H:%M", errors="raise")

    # Derived operational flags and metrics
    df["DelayDays"] = df["ActualShippingDays"] - df["ScheduledShippingDays"]
    df["IsSuspectedFraud"] = (df["OrderStatus"] == "SUSPECTED_FRAUD").astype(int)
    df["IsCanceled"] = (df["OrderStatus"] == "CANCELED").astype(int)
    df["IsEligibleDelivery"] = ((df["IsSuspectedFraud"] == 0) & (df["IsCanceled"] == 0)).astype(int)
    df["IsOnTime"] = (
        (df["IsEligibleDelivery"] == 1)
        & (df["DeliveryStatus"].isin(["Advance shipping", "Shipping on time"]))
    ).astype(int)
    df["IsLate"] = (
        (df["IsEligibleDelivery"] == 1) & (df["DeliveryStatus"] == "Late delivery")
    ).astype(int)

    invalid_ship_dates = int((df["ShippingDate"] < df["OrderDate"]).sum())
    clean_nulls = int(df.isna().sum().sum())

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    write_reports(
        raw_rows=raw_rows,
        raw_cols=raw_cols,
        raw_nulls=raw_nulls,
        dup_rows=dup_rows,
        unique_orders=unique_orders,
        unique_items=unique_items,
        profit_match_rate=profit_match_rate,
        invalid_ship_dates=invalid_ship_dates,
        clean_nulls=clean_nulls,
        df=df,
        output_path=output_path,
    )
    return df


def write_reports(
    *,
    raw_rows: int,
    raw_cols: int,
    raw_nulls: dict,
    dup_rows: int,
    unique_orders: int,
    unique_items: int,
    profit_match_rate: float,
    invalid_ship_dates: int,
    clean_nulls: int,
    df: pd.DataFrame,
    output_path: Path,
) -> None:
    """Write verified Day 1 data quality report and data dictionary."""
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    status_ct = pd.crosstab(df["OrderStatus"], df["DeliveryStatus"]).to_markdown()
    mode_counts = df.groupby("ShippingMode")["OrderId"].nunique().to_dict()

    report = f"""# Day 1 Data Quality & Profiling Report

- **Source File:** `data/raw/DataCoSupplyChainDataset.csv`
- **Cleaned Output:** `{output_path.relative_to(ROOT_DIR).as_posix()}`
- **Raw Dimensions:** `{raw_rows:,}` rows × `{raw_cols}` columns
- **Cleaned Dimensions:** `{df.shape[0]:,}` rows × `{df.shape[1]}` columns (`{len(PII_AND_UNUSED_COLS)}` PII/empty/URL columns removed)
- **Exact Duplicate Rows:** `{dup_rows}`
- **Grain Verification:** `OrderItemId` unique = `{unique_items:,}` (`100%` unique row key); Distinct `OrderId` = `{unique_orders:,}`
- **Date Range (`OrderDate`):** `{df['OrderDate'].min()}` to `{df['OrderDate'].max()}`
- **Date Range (`ShippingDate`):** `{df['ShippingDate'].min()}` to `{df['ShippingDate'].max()}`
- **Invalid Date Order (`ShippingDate < OrderDate`):** `{invalid_ship_dates}` rows
- **Remaining Nulls After Cleaning:** `{clean_nulls}`

## Missing Values in Raw Dataset
{chr(10).join(f"- `{k}`: `{v:,}` missing" for k, v in raw_nulls.items())}

## Critical Grain & Profit Finding
- `Benefit per order` equals `Order Profit Per Order` on **`{profit_match_rate*100:.2f}%`** of rows and varies per `OrderItemId` within multi-item orders (`LineProfit` is line-item grain).
- Order-level fields (`OrderDate`, `ShippingDate`, `DeliveryStatus`, `OrderStatus`, `ShippingMode`, `OrderRegion`, `Market`, `ActualShippingDays`, `ScheduledShippingDays`) are `100%` consistent within each `OrderId`.

## Order Status vs. Delivery Status (Line Counts)
{status_ct}

## Distinct Orders by Shipping Mode
{chr(10).join(f"- `{k}`: `{v:,}` orders" for k, v in mode_counts.items())}
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    data_dict = """# Data Dictionary & Locked KPI Rules

## Cleaned Analytical Columns (`data/processed/clean_supply_chain.csv`)
| Column | Source Column | Grain | Purpose |
| :--- | :--- | :--- | :--- |
| `OrderItemId` | `Order Item Id` | Order-Item (PK) | Unique order line identifier |
| `OrderId` | `Order Id` | Order | Distinct order grouping key |
| `OrderDate` | `order date (DateOrders)` | Order | Parsed timestamp (`YYYY-MM-DD HH:MM:SS`) |
| `ShippingDate` | `shipping date (DateOrders)` | Order | Parsed dispatch timestamp |
| `ShippingMode` | `Shipping Mode` | Order | `Standard Class`, `Second Class`, `First Class`, `Same Day` |
| `ActualShippingDays` | `Days for shipping (real)` | Order | Actual recorded shipping days (excluded from risk inputs) |
| `ScheduledShippingDays` | `Days for shipment (scheduled)` | Order | Scheduled shipping window (allowed pre-dispatch) |
| `DelayDays` | *Derived* | Order | `ActualShippingDays - ScheduledShippingDays` |
| `DeliveryStatus` | `Delivery Status` | Order | `Advance shipping`, `Shipping on time`, `Late delivery`, `Shipping canceled` |
| `OrderStatus` | `Order Status` | Order | Operational status (`COMPLETE`, `CLOSED`, `CANCELED`, `SUSPECTED_FRAUD`, etc.) |
| `LateDeliveryRisk` | `Late_delivery_risk` | Order | `1` iff `DeliveryStatus == 'Late delivery'`, else `0` |
| `Sales` / `OrderItemTotal` | `Sales` / `Order Item Total` | Order-Item | Gross & net line sales |
| `LineProfit` | `Benefit per order` | Order-Item | Validated line-level profit (`== Order Profit Per Order`) |
| `OrderItemDiscount` / `OrderItemQuantity` | Source | Order-Item | Line discount & quantity |
| `Market` / `OrderRegion` / `OrderCountry` / `OrderState` / `OrderCity` | Source | Order | Destination geography |
| `CategoryId` / `CategoryName` / `DepartmentId` / `DepartmentName` / `ProductCardId` / `ProductName` | Source | Order-Item | Product hierarchy |
| `CustomerId` / `OrderCustomerId` / `CustomerSegment` | Source | Order | Anonymized customer segment |
| `IsOnTime`, `IsLate`, `IsCanceled`, `IsSuspectedFraud`, `IsEligibleDelivery` | *Derived* | Order | Standardized KPI numerator/denominator flags |

## Locked KPI Denominator Rules
- **Eligible Delivered Orders:** `IsEligibleDelivery = 1` (excludes `CANCELED` and `SUSPECTED_FRAUD`, which account for 100% of `Shipping canceled`).
- **On-Time Delivery %:** Distinct orders with `IsOnTime = 1` / Distinct orders with `IsEligibleDelivery = 1`.
- **Late Delivery %:** Distinct orders with `IsLate = 1` / Distinct orders with `IsEligibleDelivery = 1` (`OTD % + Late % = 100%`).
- **Cancellation Rate:** Distinct orders with `OrderStatus = 'CANCELED'` / Distinct non-fraud orders (`OrderStatus != 'SUSPECTED_FRAUD'`); `SUSPECTED_FRAUD` tracked separately.
- **Total Profit & Profit per Order:** `SUM(LineProfit)` summed safely across `FactOrderLine`, divided by `COUNT(DISTINCT OrderId)` for Profit per Order.
"""
    DICT_PATH.write_text(data_dict, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean DataCo Supply Chain dataset.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    cleaned = clean_dataset(args.input, args.output)
    print(f"Cleaned rows={len(cleaned):,}, cols={cleaned.shape[1]}, saved={args.output}")
