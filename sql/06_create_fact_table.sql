-- 06_create_fact_table.sql
USE SmartSupplyChainDB;
GO

IF OBJECT_ID(N'dbo.FactOrderLine', N'U') IS NOT NULL DROP TABLE dbo.FactOrderLine;
IF OBJECT_ID(N'dbo.FactOrderRisk', N'U') IS NOT NULL DROP TABLE dbo.FactOrderRisk;
GO

-- 1. Order-level Fact Table (grain = OrderId)
CREATE TABLE dbo.FactOrderRisk (
    OrderId               INT           NOT NULL PRIMARY KEY,
    DateKey               INT           NOT NULL REFERENCES dbo.DimDate(DateKey),
    CustomerKey           INT           NOT NULL REFERENCES dbo.DimCustomer(CustomerKey),
    GeographyKey          INT           NOT NULL REFERENCES dbo.DimGeography(GeographyKey),
    ShippingModeKey       INT           NOT NULL REFERENCES dbo.DimShippingMode(ShippingModeKey),
    OrderDate             DATETIME2(0)  NOT NULL,
    ShippingDate          DATETIME2(0)  NOT NULL,
    PaymentType           NVARCHAR(30)  NOT NULL,
    ScheduledShippingDays INT           NOT NULL,
    ActualShippingDays    INT           NOT NULL,
    DelayDays             INT           NOT NULL,
    OrderStatus           NVARCHAR(40)  NOT NULL,
    DeliveryStatus        NVARCHAR(40)  NOT NULL,
    LateDeliveryRiskLabel BIT           NOT NULL,
    IsSuspectedFraud      BIT           NOT NULL,
    IsCanceled            BIT           NOT NULL,
    IsEligibleDelivery    BIT           NOT NULL,
    IsOnTime              BIT           NOT NULL,
    IsLate                BIT           NOT NULL,
    ItemCount             INT           NOT NULL,
    OrderSales            DECIMAL(18,4) NOT NULL,
    OrderNetTotal         DECIMAL(18,4) NOT NULL,
    OrderProfit           DECIMAL(18,4) NOT NULL,
    AvgDiscountRate       DECIMAL(10,4) NOT NULL,
    RiskScore             INT           NULL,
    RiskCategory          NVARCHAR(20)  NULL,
    ExpectedAction        NVARCHAR(200) NULL
);

;WITH OrderAgg AS (
    SELECT
        s.OrderId,
        CONVERT(INT, CONVERT(CHAR(8), CAST(MIN(s.OrderDate) AS DATE), 112)) AS DateKey,
        MIN(s.OrderCustomerId)       AS OrderCustomerId,
        MIN(s.Market)                AS Market,
        MIN(s.OrderRegion)           AS OrderRegion,
        MIN(s.OrderCountry)          AS OrderCountry,
        MIN(s.OrderState)            AS OrderState,
        MIN(s.OrderCity)             AS OrderCity,
        MIN(s.ShippingMode)          AS ShippingMode,
        MIN(s.OrderDate)             AS OrderDate,
        MIN(s.ShippingDate)          AS ShippingDate,
        MIN(s.PaymentType)           AS PaymentType,
        MIN(s.ScheduledShippingDays) AS ScheduledShippingDays,
        MIN(s.ActualShippingDays)    AS ActualShippingDays,
        MIN(s.DelayDays)             AS DelayDays,
        MIN(s.OrderStatus)           AS OrderStatus,
        MIN(s.DeliveryStatus)        AS DeliveryStatus,
        MAX(CAST(s.LateDeliveryRisk AS TINYINT))   AS LateDeliveryRiskLabel,
        MAX(CAST(s.IsSuspectedFraud AS TINYINT))   AS IsSuspectedFraud,
        MAX(CAST(s.IsCanceled AS TINYINT))         AS IsCanceled,
        MAX(CAST(s.IsEligibleDelivery AS TINYINT)) AS IsEligibleDelivery,
        MAX(CAST(s.IsOnTime AS TINYINT))           AS IsOnTime,
        MAX(CAST(s.IsLate AS TINYINT))             AS IsLate,
        COUNT(*)                     AS ItemCount,
        SUM(s.Sales)                 AS OrderSales,
        SUM(s.OrderItemTotal)        AS OrderNetTotal,
        SUM(s.LineProfit)            AS OrderProfit,
        AVG(s.OrderItemDiscountRate) AS AvgDiscountRate
    FROM dbo.stg_DataCoSupplyChain s
    GROUP BY s.OrderId
)
INSERT INTO dbo.FactOrderRisk (
    OrderId, DateKey, CustomerKey, GeographyKey, ShippingModeKey,
    OrderDate, ShippingDate, PaymentType, ScheduledShippingDays, ActualShippingDays, DelayDays,
    OrderStatus, DeliveryStatus, LateDeliveryRiskLabel,
    IsSuspectedFraud, IsCanceled, IsEligibleDelivery, IsOnTime, IsLate,
    ItemCount, OrderSales, OrderNetTotal, OrderProfit, AvgDiscountRate
)
SELECT
    o.OrderId,
    o.DateKey,
    c.CustomerKey,
    g.GeographyKey,
    m.ShippingModeKey,
    o.OrderDate,
    o.ShippingDate,
    o.PaymentType,
    o.ScheduledShippingDays,
    o.ActualShippingDays,
    o.DelayDays,
    o.OrderStatus,
    o.DeliveryStatus,
    o.LateDeliveryRiskLabel,
    o.IsSuspectedFraud,
    o.IsCanceled,
    o.IsEligibleDelivery,
    o.IsOnTime,
    o.IsLate,
    o.ItemCount,
    o.OrderSales,
    o.OrderNetTotal,
    o.OrderProfit,
    o.AvgDiscountRate
FROM OrderAgg o
JOIN dbo.DimCustomer c     ON o.OrderCustomerId = c.OrderCustomerId
JOIN dbo.DimGeography g    ON o.Market = g.Market AND o.OrderRegion = g.OrderRegion
                          AND o.OrderCountry = g.OrderCountry AND o.OrderState = g.OrderState
                          AND o.OrderCity = g.OrderCity
JOIN dbo.DimShippingMode m ON o.ShippingMode = m.ShippingMode;
GO

-- 2. Order-Line Fact Table (grain = OrderItemId)
CREATE TABLE dbo.FactOrderLine (
    OrderItemId           BIGINT        NOT NULL PRIMARY KEY,
    OrderId               INT           NOT NULL REFERENCES dbo.FactOrderRisk(OrderId),
    DateKey               INT           NOT NULL REFERENCES dbo.DimDate(DateKey),
    ProductKey            INT           NOT NULL REFERENCES dbo.DimProduct(ProductKey),
    CustomerKey           INT           NOT NULL REFERENCES dbo.DimCustomer(CustomerKey),
    GeographyKey          INT           NOT NULL REFERENCES dbo.DimGeography(GeographyKey),
    ShippingModeKey       INT           NOT NULL REFERENCES dbo.DimShippingMode(ShippingModeKey),
    OrderItemQuantity     INT           NOT NULL,
    ProductPrice          DECIMAL(18,4) NOT NULL,
    Sales                 DECIMAL(18,4) NOT NULL,
    OrderItemDiscount     DECIMAL(18,4) NOT NULL,
    OrderItemDiscountRate DECIMAL(10,4) NOT NULL,
    OrderItemTotal        DECIMAL(18,4) NOT NULL,
    LineProfit            DECIMAL(18,4) NOT NULL,
    OrderItemProfitRatio  DECIMAL(10,4) NOT NULL
);

INSERT INTO dbo.FactOrderLine (
    OrderItemId, OrderId, DateKey, ProductKey, CustomerKey, GeographyKey, ShippingModeKey,
    OrderItemQuantity, ProductPrice, Sales, OrderItemDiscount, OrderItemDiscountRate,
    OrderItemTotal, LineProfit, OrderItemProfitRatio
)
SELECT
    s.OrderItemId,
    s.OrderId,
    CONVERT(INT, CONVERT(CHAR(8), CAST(s.OrderDate AS DATE), 112)) AS DateKey,
    p.ProductKey,
    c.CustomerKey,
    g.GeographyKey,
    m.ShippingModeKey,
    s.OrderItemQuantity,
    s.ProductPrice,
    s.Sales,
    s.OrderItemDiscount,
    s.OrderItemDiscountRate,
    s.OrderItemTotal,
    s.LineProfit,
    s.OrderItemProfitRatio
FROM dbo.stg_DataCoSupplyChain s
JOIN dbo.DimProduct p      ON s.ProductCardId = p.ProductCardId
JOIN dbo.DimCustomer c     ON s.OrderCustomerId = c.OrderCustomerId
JOIN dbo.DimGeography g    ON s.Market = g.Market AND s.OrderRegion = g.OrderRegion
                          AND s.OrderCountry = g.OrderCountry AND s.OrderState = g.OrderState
                          AND s.OrderCity = g.OrderCity
JOIN dbo.DimShippingMode m ON s.ShippingMode = m.ShippingMode;
GO

-- Performance Indexes
CREATE NONCLUSTERED INDEX IX_FactOrderRisk_DateKey ON dbo.FactOrderRisk(DateKey);
CREATE NONCLUSTERED INDEX IX_FactOrderRisk_Geo_Mode ON dbo.FactOrderRisk(GeographyKey, ShippingModeKey);
CREATE NONCLUSTERED INDEX IX_FactOrderRisk_RiskCat ON dbo.FactOrderRisk(RiskCategory, RiskScore);
CREATE NONCLUSTERED INDEX IX_FactOrderLine_OrderId ON dbo.FactOrderLine(OrderId);
CREATE NONCLUSTERED INDEX IX_FactOrderLine_DateProduct ON dbo.FactOrderLine(DateKey, ProductKey);
GO
