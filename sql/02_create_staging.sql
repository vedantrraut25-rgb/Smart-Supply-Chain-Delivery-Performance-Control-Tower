-- 02_create_staging.sql
USE SmartSupplyChainDB;
GO

IF OBJECT_ID(N'dbo.stg_DataCoSupplyChain', N'U') IS NOT NULL
    DROP TABLE dbo.stg_DataCoSupplyChain;
GO

CREATE TABLE dbo.stg_DataCoSupplyChain (
    PaymentType             NVARCHAR(30)   NOT NULL,
    ActualShippingDays      INT            NOT NULL,
    ScheduledShippingDays   INT            NOT NULL,
    LineProfit              DECIMAL(18,4)  NOT NULL,
    SalesPerCustomer        DECIMAL(18,4)  NOT NULL,
    DeliveryStatus          NVARCHAR(40)   NOT NULL,
    LateDeliveryRisk        BIT            NOT NULL,
    CategoryId              INT            NOT NULL,
    CategoryName            NVARCHAR(80)   NOT NULL,
    CustomerId              INT            NOT NULL,
    CustomerSegment         NVARCHAR(40)   NOT NULL,
    DepartmentId            INT            NOT NULL,
    DepartmentName          NVARCHAR(80)   NOT NULL,
    Latitude                DECIMAL(11,7)  NOT NULL,
    Longitude               DECIMAL(11,7)  NOT NULL,
    Market                  NVARCHAR(40)   NOT NULL,
    OrderCity               NVARCHAR(100)  NOT NULL,
    OrderCountry            NVARCHAR(80)   NOT NULL,
    OrderCustomerId         INT            NOT NULL,
    OrderDate               DATETIME2(0)   NOT NULL,
    OrderId                 INT            NOT NULL,
    OrderItemCardprodId     INT            NOT NULL,
    OrderItemDiscount       DECIMAL(18,4)  NOT NULL,
    OrderItemDiscountRate   DECIMAL(10,4)  NOT NULL,
    OrderItemId             BIGINT         NOT NULL,
    OrderItemProductPrice   DECIMAL(18,4)  NOT NULL,
    OrderItemProfitRatio    DECIMAL(10,4)  NOT NULL,
    OrderItemQuantity       INT            NOT NULL,
    Sales                   DECIMAL(18,4)  NOT NULL,
    OrderItemTotal          DECIMAL(18,4)  NOT NULL,
    OrderProfitPerOrder     DECIMAL(18,4)  NOT NULL,
    OrderRegion             NVARCHAR(60)   NOT NULL,
    OrderState              NVARCHAR(100)  NOT NULL,
    OrderStatus             NVARCHAR(40)   NOT NULL,
    ProductCardId           INT            NOT NULL,
    ProductCategoryId       INT            NOT NULL,
    ProductName             NVARCHAR(150)  NOT NULL,
    ProductPrice            DECIMAL(18,4)  NOT NULL,
    ProductStatus           INT            NOT NULL,
    ShippingDate            DATETIME2(0)   NOT NULL,
    ShippingMode            NVARCHAR(40)   NOT NULL,
    DelayDays               INT            NOT NULL,
    IsSuspectedFraud        BIT            NOT NULL,
    IsCanceled              BIT            NOT NULL,
    IsEligibleDelivery      BIT            NOT NULL,
    IsOnTime                BIT            NOT NULL,
    IsLate                  BIT            NOT NULL
);
GO
