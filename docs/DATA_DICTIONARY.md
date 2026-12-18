# Data Dictionary & Locked KPI Rules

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
