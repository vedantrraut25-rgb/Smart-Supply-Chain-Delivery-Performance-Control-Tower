-- 04_data_cleaning.sql
USE SmartSupplyChainDB;
GO

-- Standardize string trimming & verify derived flags in staging
UPDATE dbo.stg_DataCoSupplyChain
SET
    PaymentType     = LTRIM(RTRIM(PaymentType)),
    DeliveryStatus  = LTRIM(RTRIM(DeliveryStatus)),
    CategoryName    = LTRIM(RTRIM(CategoryName)),
    CustomerSegment = LTRIM(RTRIM(CustomerSegment)),
    DepartmentName  = LTRIM(RTRIM(DepartmentName)),
    Market          = LTRIM(RTRIM(Market)),
    OrderCity       = LTRIM(RTRIM(OrderCity)),
    OrderCountry    = LTRIM(RTRIM(OrderCountry)),
    OrderRegion     = LTRIM(RTRIM(OrderRegion)),
    OrderState      = LTRIM(RTRIM(OrderState)),
    OrderStatus     = LTRIM(RTRIM(OrderStatus)),
    ProductName     = LTRIM(RTRIM(ProductName)),
    ShippingMode    = LTRIM(RTRIM(ShippingMode)),
    DelayDays       = ActualShippingDays - ScheduledShippingDays;
GO
