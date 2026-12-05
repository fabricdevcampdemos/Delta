CREATE   PROCEDURE [dbo].[refresh_customers]
AS
BEGIN
    SET NOCOUNT ON;
    TRUNCATE TABLE [dbo].[customers];
    EXEC sys.sp_executesql N'
        INSERT INTO [dbo].[customers]([CustomerId], [Country], [City], [DOB], [Customer], [Age]) 
        SELECT 
            [CustomerId], 
            [Country], 
            [City], 
            [DOB],
            [Customer] = CONCAT([FirstName], '' '', [LastName]),
            [Age] = YEAR(CURRENT_TIMESTAMP) - YEAR([DOB])
        FROM [sales_silver].[dbo].[customers];
    ';
END;

GO