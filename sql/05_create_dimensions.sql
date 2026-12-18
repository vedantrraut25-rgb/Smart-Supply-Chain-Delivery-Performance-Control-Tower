-- 05_create_dimensions.sql
USE SmartSupplyChainDB;
GO

IF OBJECT_ID(N'dbo.FactOrderLine', N'U') IS NOT NULL DROP TABLE dbo.FactOrderLine;
IF OBJECT_ID(N'dbo.FactOrderRisk', N'U') IS NOT NULL DROP TABLE dbo.FactOrderRisk;
IF OBJECT_ID(N'dbo.DimDate', N'U') IS NOT NULL DROP TABLE dbo.DimDate;
IF OBJECT_ID(N'dbo.DimProduct', N'U') IS NOT NULL DROP TABLE dbo.DimProduct;
IF OBJECT_ID(N'dbo.DimCustomer', N'U') IS NOT NULL DROP TABLE dbo.DimCustomer;
IF OBJECT_ID(N'dbo.DimGeography', N'U') IS NOT NULL DROP TABLE dbo.DimGeography;
IF OBJECT_ID(N'dbo.DimShippingMode', N'U') IS NOT NULL DROP TABLE dbo.DimShippingMode;
GO

-- 1. DimDate
CREATE TABLE dbo.DimDate (
    DateKey      INT          NOT NULL PRIMARY KEY,
    FullDate     DATE         NOT NULL UNIQUE,
    YearNum      INT          NOT NULL,
    QuarterNum   INT          NOT NULL,
    MonthNum     INT          NOT NULL,
    MonthName    NVARCHAR(20) NOT NULL,
    YearMonth    CHAR(7)      NOT NULL,
    DayOfWeekNum INT          NOT NULL,
    DayName      NVARCHAR(20) NOT NULL
);

WITH AllDates AS (
    SELECT CAST(OrderDate AS DATE) AS FullDate FROM dbo.stg_DataCoSupplyChain
    UNION
    SELECT CAST(ShippingDate AS DATE) AS FullDate FROM dbo.stg_DataCoSupplyChain
)
INSERT INTO dbo.DimDate (DateKey, FullDate, YearNum, QuarterNum, MonthNum, MonthName, YearMonth, DayOfWeekNum, DayName)
SELECT
    CONVERT(INT, CONVERT(CHAR(8), FullDate, 112)) AS DateKey,
    FullDate,
    YEAR(FullDate),
    DATEPART(QUARTER, FullDate),
    MONTH(FullDate),
    DATENAME(MONTH, FullDate),
    CONVERT(CHAR(7), FullDate, 120),
    DATEPART(WEEKDAY, FullDate),
    DATENAME(WEEKDAY, FullDate)
FROM AllDates;
GO

-- 2. DimProduct
CREATE TABLE dbo.DimProduct (
    ProductKey     INT           IDENTITY(1,1) NOT NULL PRIMARY KEY,
    ProductCardId  INT           NOT NULL UNIQUE,
    ProductName    NVARCHAR(150) NOT NULL,
    CategoryId     INT           NOT NULL,
    CategoryName   NVARCHAR(80)  NOT NULL,
    DepartmentId   INT           NOT NULL,
    DepartmentName NVARCHAR(80)  NOT NULL
);

WITH DedupProduct AS (
    SELECT
        ProductCardId, ProductName, CategoryId, CategoryName, DepartmentId, DepartmentName,
        ROW_NUMBER() OVER (PARTITION BY ProductCardId ORDER BY ProductName) AS rn
    FROM dbo.stg_DataCoSupplyChain
)
INSERT INTO dbo.DimProduct (ProductCardId, ProductName, CategoryId, CategoryName, DepartmentId, DepartmentName)
SELECT ProductCardId, ProductName, CategoryId, CategoryName, DepartmentId, DepartmentName
FROM DedupProduct
WHERE rn = 1;
GO

-- 3. DimCustomer
CREATE TABLE dbo.DimCustomer (
    CustomerKey     INT          IDENTITY(1,1) NOT NULL PRIMARY KEY,
    OrderCustomerId INT          NOT NULL UNIQUE,
    CustomerSegment NVARCHAR(40) NOT NULL
);

WITH DedupCustomer AS (
    SELECT
        OrderCustomerId, CustomerSegment,
        ROW_NUMBER() OVER (PARTITION BY OrderCustomerId ORDER BY CustomerSegment) AS rn
    FROM dbo.stg_DataCoSupplyChain
)
INSERT INTO dbo.DimCustomer (OrderCustomerId, CustomerSegment)
SELECT OrderCustomerId, CustomerSegment
FROM DedupCustomer
WHERE rn = 1;
GO

-- 4. DimGeography
CREATE TABLE dbo.DimGeography (
    GeographyKey INT           IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Market       NVARCHAR(40)  NOT NULL,
    OrderRegion  NVARCHAR(60)  NOT NULL,
    OrderCountry NVARCHAR(80)  NOT NULL,
    OrderState   NVARCHAR(100) NOT NULL,
    OrderCity    NVARCHAR(100) NOT NULL,
    CONSTRAINT UQ_DimGeography UNIQUE (Market, OrderRegion, OrderCountry, OrderState, OrderCity)
);

INSERT INTO dbo.DimGeography (Market, OrderRegion, OrderCountry, OrderState, OrderCity)
SELECT DISTINCT Market, OrderRegion, OrderCountry, OrderState, OrderCity
FROM dbo.stg_DataCoSupplyChain;
GO

-- 5. DimShippingMode
CREATE TABLE dbo.DimShippingMode (
    ShippingModeKey      INT          IDENTITY(1,1) NOT NULL PRIMARY KEY,
    ShippingMode         NVARCHAR(40) NOT NULL UNIQUE,
    ScheduledDaysAvg     DECIMAL(5,2) NOT NULL
);

INSERT INTO dbo.DimShippingMode (ShippingMode, ScheduledDaysAvg)
SELECT
    ShippingMode,
    CAST(AVG(CAST(ScheduledShippingDays AS DECIMAL(10,2))) AS DECIMAL(5,2))
FROM dbo.stg_DataCoSupplyChain
GROUP BY ShippingMode;
GO
