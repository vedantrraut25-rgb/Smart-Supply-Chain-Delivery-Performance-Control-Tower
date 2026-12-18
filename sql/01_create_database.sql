-- 01_create_database.sql
IF DB_ID(N'SmartSupplyChainDB') IS NULL
BEGIN
    CREATE DATABASE SmartSupplyChainDB;
END
GO
