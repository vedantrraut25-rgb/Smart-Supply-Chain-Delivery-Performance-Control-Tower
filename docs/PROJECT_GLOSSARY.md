# Project Glossary & Technical Learning Guide

**Project:** Smart Supply Chain & Delivery Performance Control Tower  
**Document Purpose:** Standalone, beginner-friendly technical glossary explaining every architectural, database, analytics, BI, and risk-modeling concept used in `PROJECT_BLUEPRINT.md`.

---

## 1. Supply Chain & Business Metrics

| Term | Full Form | Simple Explanation | Role in This Project | Example |
| :--- | :--- | :--- | :--- | :--- |
| **Control Tower** | Supply Chain Control Tower | A centralized dashboard and monitoring hub that brings together order, shipping, and risk metrics in one place so managers can spot issues early. | Core concept behind the 4-page Power BI solution. | Checking Page 1 to see which region's Late Delivery % spiked this month. |
| **OTD / On-Time Delivery %** | On-Time Delivery Rate | Percentage of eligible delivered orders that arrived on or before their scheduled delivery window. | Primary reliability KPI on Page 1 & Page 2 (`On-Time Orders / Eligible Delivered Orders x 100`). | If 874 of 1,000 delivered orders arrived on time or early, OTD = `87.4%`. |
| **Late Delivery %** | Late Delivery Rate | Percentage of eligible delivered orders that arrived after their scheduled delivery window. | Core problem indicator tracked across shipping modes, regions, and categories. | `126 / 1,000 = 12.6%` late delivery rate. |
| **Delay Days** | Shipping Delay Duration | Difference between actual shipping days and scheduled shipping days (`Actual - Scheduled`). | Measures severity of lateness (e.g., 1 day late vs. 5 days late). | Scheduled `4` days, actual `6` days -> `+2` delay days. |
| **Cancellation Rate** | Order Cancellation Rate | Share of distinct eligible orders that were canceled rather than delivered. | Tracks lost demand and operational failures separately from late deliveries. | `390` canceled out of `10,000` eligible orders = `3.9%`. |
| **Shipping Mode** | Method / Class of Shipment | Service tier chosen to ship an order (e.g., `Standard Class`, `Second Class`, `First Class`, `Same Day` in DataCo). | Major driver of both delivery speed and late-delivery risk. | Comparing `Standard Class` volume vs. `First Class` late rate. |
| **Order-Level vs. Line-Level Grain** | Data Granularity | Whether one row represents an entire customer order (`Order Id`) or one product item inside an order (`Order Item Id`). | Critical modeling rule: prevents double-counting distinct orders or order-level profit. | Order `#1001` with 3 items has 3 rows in `FactOrderLine` but 1 row in `FactOrderRisk`. |

---

## 2. Database & Data Engineering Concepts

| Term | Full Form | Simple Explanation | Role in This Project | Example |
| :--- | :--- | :--- | :--- | :--- |
| **RDBMS** | Relational Database Management System | Software that stores structured tables linked by keys and queried with SQL. | **Microsoft SQL Server Express** (`SmartSupplyChainDB`) serves as our single source of KPI truth. | Storing `FactOrderLine` linked to `DimProduct`. |
| **Staging Table** | Raw Landing Table | A temporary/raw table where imported CSV data lands before type casting, validation, and cleaning. | `stg_DataCoSupplyChain` receives the PII-stripped CSV before populating the star schema. | Catching bad date strings in staging before moving to `FactOrderRisk`. |
| **Star Schema** | Dimensional Data Model | A database design with central numeric **Fact** tables surrounded by descriptive **Dimension** tables. | Powers fast SQL analytical views and clean single-direction relationships in Power BI. | `FactOrderLine` surrounded by `DimDate`, `DimProduct`, `DimCustomer`, `DimGeography`, `DimShippingMode`. |
| **Fact Table** | Measurement Table | Table holding quantitative events or measurements (sales, quantity, profit, risk score) and foreign keys. | `FactOrderLine` (line metrics) and `FactOrderRisk` (order delivery & risk metrics). | Row storing `OrderItemId=501, Sales=199.99, OrderItemQuantity=2`. |
| **Dimension Table** | Context / Lookup Table | Table storing descriptive attributes used to filter and group facts (who, what, where, when, how). | `DimDate`, `DimProduct`, `DimCustomer`, `DimGeography`, `DimShippingMode`. | `DimGeography` containing `Market`, `OrderRegion`, `OrderCountry`. |
| **Primary Key (PK)** | Primary Key | A column (or set of columns) that uniquely identifies every row in a table with no duplicates or nulls. | `OrderItemId` in `FactOrderLine`; `OrderId` in `FactOrderRisk`. | `OrderItemId = 104522` maps to exactly one order line. |
| **Foreign Key (FK)** | Foreign Key | A column in one table that references the Primary Key of another table to enforce valid links. | `ProductKey` in `FactOrderLine` links to `DimProduct(ProductKey)`. | Ensures every order line references a valid product in `DimProduct`. |
| **SQL View** | Virtual Table | A saved SQL `SELECT` query treated like a table so downstream tools read standardized logic. | `vw_DeliveryPerformance`, `vw_RegionalPerformance`, `vw_Profitability`. | Power BI and Excel query the same KPI view without rewriting joins. |
| **ODBC** | Open Database Connectivity | A standard Windows driver bridge allowing Python and BI tools to talk to SQL Server. | `pyodbc` + **ODBC Driver 17/18** connects Python scripts to `localhost\SQLEXPRESS`. | `TrustServerCertificate=yes` allows encrypted local SQL Express connections. |
| **PII** | Personally Identifiable Information | Data that can identify a specific person (names, emails, passwords, street addresses). | Stripped during Day 1 Python cleaning so private fields never enter SQL Server or GitHub. | Dropping `Customer Email`, `Customer Password`, `Customer Fname/Lname`. |

---

## 3. Python, Analytics & Business Intelligence Concepts

| Term | Full Form | Simple Explanation | Role in This Project | Example |
| :--- | :--- | :--- | :--- | :--- |
| **EDA** | Exploratory Data Analysis | Investigating a dataset with summary statistics and charts to discover patterns, anomalies, and hypotheses. | Day 3 notebooks (`01_data_profiling.ipynb`, `02_eda.ipynb`) inspect distributions and delays. | Checking late rate differences across `Market` and `Shipping Mode`. |
| **DAX** | Data Analysis Expressions | Formula language used in Power BI to calculate dynamic measures under user filter selections. | Computes KPIs (Total Orders, OTD %, Profit/Order) in `Smart_Supply_Chain.pbix`. | `On-Time Delivery % = DIVIDE([On-Time Orders], [Eligible Delivered Orders], 0)` |
| **Single-Direction Filter** | Relationship Filter Propagation | A Power BI model rule where filters flow strictly from Dimension (`1`) to Fact (`*`). | Prevents ambiguous filter paths and circular dependencies in the Star Schema. | Selecting `Market = Europe` in `DimGeography` filters `FactOrderLine` and `FactOrderRisk`. |
| **Drill-Through** | Contextual Page Navigation | Right-clicking a visual/row in Power BI to jump to a detail page filtered to that exact item. | Lets a manager jump from an aggregate chart on Page 1 to order-level details on Page 4. | Drilling through `Order ID = 10021` to inspect its Risk Score and Action. |

---

## 4. Risk Scoring & Machine Learning Concepts

| Term | Full Form | Simple Explanation | Role in This Project | Example |
| :--- | :--- | :--- | :--- | :--- |
| **Rule-Based Risk Scoring** | Heuristic Weighted Scoring | Assigning a transparent 0–100 priority score using weighted operational rules instead of a black-box model. | **Core Day 4 deliverable**: ranks orders into High (`70-100`), Medium (`40-69`), Low (`0-39`). | Poor mode (`+25`) + high-delay region (`+20`) + risky window (`+20`) = `65` (Medium). |
| **Data / Target Leakage** | Information Leakage | Accidentally feeding information from the future (after delivery) into a prediction or risk score. | Strictly prohibited: `Days for shipping (real)` and `Delivery Status` cannot be scoring inputs. | Predicting lateness using `ActualShippingDays` gives fake accuracy and fails in real operations. |
| **Chronological Split** | Time-Ordered Validation Split | Splitting historical data by date (earlier orders for calibration/training, later orders for evaluation). | Prevents future patterns from leaking backward into earlier rule weights or optional ML training. | Calibrating regional delay weights on the first 70% of dates and testing on the latest 30%. |
| **Random Forest** | Random Forest Classifier | An ensemble ML algorithm that combines many decision trees to predict categories (e.g., Late vs. On-Time). | **Optional Phase 2 extension** (only built if Core Days 1–7 deliverables are complete). | Predicting `Late_delivery_risk` from pre-dispatch features and comparing against a simple baseline. |
| **ROC-AUC** | Area Under the Receiver Operating Characteristic Curve | Metric from `0.5` (random guess) to `1.0` (perfect separation) measuring how well a classifier ranks risky orders higher than safe ones. | Used alongside Precision, Recall, and F1 if the optional ML extension is executed. | Comparing Random Forest ROC-AUC against the majority-class and rule-based baselines. |
