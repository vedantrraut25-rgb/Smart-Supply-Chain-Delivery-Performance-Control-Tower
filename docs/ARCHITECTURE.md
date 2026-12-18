# System Architecture

- **Pattern:** Layered Analytical Pipeline + SQL Server Star Schema + Power BI Presentation.
- **Flow:** `data/raw/*.csv` → `python/cleaning.py` (PII removal, validation) → `data/processed/clean_supply_chain.csv` → `SmartSupplyChainDB` (`stg_DataCoSupplyChain` → `FactOrderLine` + `FactOrderRisk` + `DimDate`/`DimProduct`/`DimCustomer`/`DimGeography`/`DimShippingMode` → KPI views) → `python/risk_scoring.py` → Power BI Desktop & Excel.
- **Verified Finding (Day 1):** `Benefit per order` and `Order Profit Per Order` are line-item profit values; `Order Id` delivery/date/region attributes are 100% consistent across items within each order.
