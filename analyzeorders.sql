select * from FactInternetSales
SELECT
    p.ProductKey,
    p.EnglishProductName AS ProductName,
	year(orderdate) as YearofSale,
    COUNT(f.SalesOrderNumber) AS TotalOrders,
    SUM(f.SalesAmount) AS TotalSales
FROM
    FactInternetSales f
JOIN
    DimProduct p
ON
    f.ProductKey = p.ProductKey
GROUP BY
    p.ProductKey, p.EnglishProductName,year(orderdate)
ORDER BY
    TotalSales DESC;