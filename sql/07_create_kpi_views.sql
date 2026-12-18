-- 07_create_kpi_views.sql
USE SmartSupplyChainDB;
GO

CREATE OR ALTER VIEW dbo.vw_DeliveryPerformance AS
SELECT
    d.YearNum,
    d.MonthNum,
    d.YearMonth,
    COUNT(*)                                                                  AS TotalOrders,
    SUM(CAST(f.IsEligibleDelivery AS INT))                                    AS EligibleDeliveredOrders,
    SUM(CAST(f.IsOnTime AS INT))                                              AS OnTimeOrders,
    SUM(CAST(f.IsLate AS INT))                                                AS LateOrders,
    SUM(CAST(f.IsCanceled AS INT))                                            AS CanceledOrders,
    SUM(CAST(f.IsSuspectedFraud AS INT))                                      AS SuspectedFraudOrders,
    CAST(100.0 * SUM(CAST(f.IsOnTime AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS OnTimeDeliveryPct,
    CAST(100.0 * SUM(CAST(f.IsLate AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS LateDeliveryPct,
    CAST(100.0 * SUM(CAST(f.IsCanceled AS INT))
         / NULLIF(SUM(CASE WHEN f.IsSuspectedFraud = 0 THEN 1 ELSE 0 END), 0) AS DECIMAL(6,2)) AS CancellationRatePct,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.ActualShippingDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgShippingDays,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.ScheduledShippingDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgScheduledDays,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.DelayDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgDelayDays,
    CAST(SUM(f.OrderSales) AS DECIMAL(18,2))                                  AS TotalSales,
    CAST(SUM(f.OrderProfit) AS DECIMAL(18,2))                                 AS TotalProfit,
    CAST(SUM(f.OrderProfit) / NULLIF(COUNT(*), 0) AS DECIMAL(18,2))           AS ProfitPerOrder
FROM dbo.FactOrderRisk f
JOIN dbo.DimDate d ON f.DateKey = d.DateKey
GROUP BY d.YearNum, d.MonthNum, d.YearMonth;
GO

CREATE OR ALTER VIEW dbo.vw_ShippingModePerformance AS
SELECT
    m.ShippingMode,
    COUNT(*)                                                                  AS TotalOrders,
    SUM(CAST(f.IsEligibleDelivery AS INT))                                    AS EligibleDeliveredOrders,
    SUM(CAST(f.IsOnTime AS INT))                                              AS OnTimeOrders,
    SUM(CAST(f.IsLate AS INT))                                                AS LateOrders,
    CAST(100.0 * SUM(CAST(f.IsOnTime AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS OnTimeDeliveryPct,
    CAST(100.0 * SUM(CAST(f.IsLate AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS LateDeliveryPct,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.ActualShippingDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgShippingDays,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.ScheduledShippingDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgScheduledDays,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.DelayDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgDelayDays,
    CAST(SUM(f.OrderSales) AS DECIMAL(18,2))                                  AS TotalSales,
    CAST(SUM(f.OrderProfit) AS DECIMAL(18,2))                                 AS TotalProfit
FROM dbo.FactOrderRisk f
JOIN dbo.DimShippingMode m ON f.ShippingModeKey = m.ShippingModeKey
GROUP BY m.ShippingMode;
GO

CREATE OR ALTER VIEW dbo.vw_RegionalPerformance AS
SELECT
    g.Market,
    g.OrderRegion,
    g.OrderCountry,
    COUNT(*)                                                                  AS TotalOrders,
    SUM(CAST(f.IsEligibleDelivery AS INT))                                    AS EligibleDeliveredOrders,
    SUM(CAST(f.IsOnTime AS INT))                                              AS OnTimeOrders,
    SUM(CAST(f.IsLate AS INT))                                                AS LateOrders,
    SUM(CAST(f.IsCanceled AS INT))                                            AS CanceledOrders,
    CAST(100.0 * SUM(CAST(f.IsOnTime AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS OnTimeDeliveryPct,
    CAST(100.0 * SUM(CAST(f.IsLate AS INT))
         / NULLIF(SUM(CAST(f.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS LateDeliveryPct,
    CAST(100.0 * SUM(CAST(f.IsCanceled AS INT))
         / NULLIF(SUM(CASE WHEN f.IsSuspectedFraud = 0 THEN 1 ELSE 0 END), 0) AS DECIMAL(6,2)) AS CancellationRatePct,
    CAST(AVG(CASE WHEN f.IsEligibleDelivery = 1 THEN CAST(f.DelayDays AS FLOAT) END) AS DECIMAL(6,2)) AS AvgDelayDays,
    CAST(SUM(f.OrderSales) AS DECIMAL(18,2))                                  AS TotalSales,
    CAST(SUM(f.OrderProfit) AS DECIMAL(18,2))                                 AS TotalProfit,
    CAST(SUM(f.OrderProfit) / NULLIF(COUNT(*), 0) AS DECIMAL(18,2))           AS ProfitPerOrder
FROM dbo.FactOrderRisk f
JOIN dbo.DimGeography g ON f.GeographyKey = g.GeographyKey
GROUP BY g.Market, g.OrderRegion, g.OrderCountry;
GO

CREATE OR ALTER VIEW dbo.vw_Profitability AS
SELECT
    p.DepartmentName,
    p.CategoryName,
    COUNT(DISTINCT l.OrderId)                                                 AS OrderCount,
    COUNT(*)                                                                  AS LineCount,
    SUM(l.OrderItemQuantity)                                                  AS TotalUnits,
    CAST(SUM(l.Sales) AS DECIMAL(18,2))                                       AS TotalSales,
    CAST(SUM(l.OrderItemDiscount) AS DECIMAL(18,2))                           AS TotalDiscount,
    CAST(SUM(l.OrderItemTotal) AS DECIMAL(18,2))                              AS NetSales,
    CAST(SUM(l.LineProfit) AS DECIMAL(18,2))                                  AS TotalProfit,
    CAST(100.0 * SUM(CAST(o.IsLate AS INT))
         / NULLIF(SUM(CAST(o.IsEligibleDelivery AS INT)), 0) AS DECIMAL(6,2)) AS LineLateDeliveryPct
FROM dbo.FactOrderLine l
JOIN dbo.DimProduct p    ON l.ProductKey = p.ProductKey
JOIN dbo.FactOrderRisk o ON l.OrderId = o.OrderId
GROUP BY p.DepartmentName, p.CategoryName;
GO
