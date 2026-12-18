-- 03_data_validation.sql
USE SmartSupplyChainDB;
GO

SELECT
    COUNT(*)                        AS TotalLineRows,
    COUNT(DISTINCT OrderItemId)     AS UniqueOrderItems,
    COUNT(DISTINCT OrderId)         AS UniqueOrders,
    MIN(OrderDate)                  AS MinOrderDate,
    MAX(OrderDate)                  AS MaxOrderDate,
    SUM(CASE WHEN ShippingDate < OrderDate THEN 1 ELSE 0 END) AS InvalidDateRows,
    SUM(CASE WHEN Sales < 0 OR OrderItemQuantity <= 0 THEN 1 ELSE 0 END) AS InvalidSalesOrQty,
    SUM(CASE WHEN LineProfit < 0 THEN 1 ELSE 0 END) AS NegativeProfitLines
FROM dbo.stg_DataCoSupplyChain;

-- Verify OrderId grain consistency for order-level columns
SELECT
    COUNT(*) AS InconsistentOrders
FROM (
    SELECT OrderId
    FROM dbo.stg_DataCoSupplyChain
    GROUP BY OrderId
    HAVING COUNT(DISTINCT OrderDate) > 1
        OR COUNT(DISTINCT DeliveryStatus) > 1
        OR COUNT(DISTINCT OrderStatus) > 1
        OR COUNT(DISTINCT ShippingMode) > 1
        OR COUNT(DISTINCT OrderRegion) > 1
) t;
GO
