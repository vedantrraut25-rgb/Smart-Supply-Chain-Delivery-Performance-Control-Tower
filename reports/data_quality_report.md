# Day 1 Data Quality & Profiling Report

- **Source File:** `data/raw/DataCoSupplyChainDataset.csv`
- **Cleaned Output:** `data/processed/clean_supply_chain.csv`
- **Raw Dimensions:** `180,519` rows × `53` columns
- **Cleaned Dimensions:** `180,519` rows × `47` columns (`12` PII/empty/URL columns removed)
- **Exact Duplicate Rows:** `0`
- **Grain Verification:** `OrderItemId` unique = `180,519` (`100%` unique row key); Distinct `OrderId` = `65,752`
- **Date Range (`OrderDate`):** `2015-01-01 00:00:00` to `2018-01-31 23:38:00`
- **Date Range (`ShippingDate`):** `2015-01-03 00:00:00` to `2018-02-06 22:14:00`
- **Invalid Date Order (`ShippingDate < OrderDate`):** `0` rows
- **Remaining Nulls After Cleaning:** `0`

## Missing Values in Raw Dataset
- `Customer Lname`: `8` missing
- `Customer Zipcode`: `3` missing
- `Order Zipcode`: `155,679` missing
- `Product Description`: `180,519` missing

## Critical Grain & Profit Finding
- `Benefit per order` equals `Order Profit Per Order` on **`100.00%`** of rows and varies per `OrderItemId` within multi-item orders (`LineProfit` is line-item grain).
- Order-level fields (`OrderDate`, `ShippingDate`, `DeliveryStatus`, `OrderStatus`, `ShippingMode`, `OrderRegion`, `Market`, `ActualShippingDays`, `ScheduledShippingDays`) are `100%` consistent within each `OrderId`.

## Order Status vs. Delivery Status (Line Counts)
| OrderStatus     |   Advance shipping |   Late delivery |   Shipping canceled |   Shipping on time |
|:----------------|-------------------:|----------------:|--------------------:|-------------------:|
| CANCELED        |                  0 |               0 |                3692 |                  0 |
| CLOSED          |               4809 |           11109 |                   0 |               3698 |
| COMPLETE        |              14136 |           34199 |                   0 |              11156 |
| ON_HOLD         |               2413 |            5450 |                   0 |               1941 |
| PAYMENT_REVIEW  |                420 |            1082 |                   0 |                391 |
| PENDING         |               4857 |           11712 |                   0 |               3658 |
| PENDING_PAYMENT |               9588 |           22922 |                   0 |               7322 |
| PROCESSING      |               5369 |           12503 |                   0 |               4030 |
| SUSPECTED_FRAUD |                  0 |               0 |                4062 |                  0 |

## Distinct Orders by Shipping Mode
- `First Class`: `10,079` orders
- `Same Day`: `3,571` orders
- `Second Class`: `12,778` orders
- `Standard Class`: `39,324` orders
