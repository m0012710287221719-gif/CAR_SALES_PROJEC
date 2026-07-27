SELECT TOP (1000) [ID]
      ,[Distributor Name]
      ,[Location]
      ,[Car Name]
      ,[Manufacturer Name]
      ,[Car Type]
      ,[Color]
      ,[Gearbox]
      ,[Number of Seats]
      ,[Number of Doors]
      ,[Energy]
      ,[Manufactured Year]
      ,[Price-$]
      ,[Mileage-KM]
      ,[Engine Power-HP]
      ,[Purchased Date]
      ,[Car Sale Status]
      ,[Sold Date]
      ,[Purchased Price-$]
      ,[Sold Price-$]
      ,[Margin-%]
      ,[Sales Agent Name]
      ,[Sales Rating]
      ,[Sales Commission-$]
      ,[Feedback]
      ,[F26]
      ,[F27]
      ,[F28]
      ,[F29]
  FROM [used_car_project].[dbo].[used_car_sales$]
select COUNT(*) AS Total_Cars
  from [used_car_project].[dbo].[used_car_sales$];
  select [Car Sale Status],
  COUNT(*)as Number_of_Cars
  from [used_car_project].[dbo].[used_car_sales$]
  group by [Car Sale Status]
  select COUNT(case when [Car Sale Status]='sold' then 1 end)*100/COUNT(*)as sale_percentage
  from [used_car_project].[dbo].[used_car_sales$];
  select SUM([Sold Price-$]) as Total_sales
  from [used_car_project].[dbo].[used_car_sales$];
  select SUM([Purchased Price-$]) as Total_purchased
   from [used_car_project].[dbo].[used_car_sales$];
   select MAX([Sold Price-$]) as max_sold_price
   from [used_car_project].[dbo].[used_car_sales$];
 SELECT MIN([Sold Price-$]) AS Min_Sold_Price
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold';
   select AVG([Sold Price-$]) as average_sold_price
   from [used_car_project].[dbo].[used_car_sales$]
   WHERE [Car Sale Status] = 'Sold';
   SELECT [Sales Agent Name],
SUM([Margin-%]) AS Total_Profit
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold'
GROUP BY [Sales Agent Name]
ORDER BY Total_Profit DESC;
SELECT [Distributor Name],
SUM([Margin-%]) AS Total_Profit
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold'
GROUP BY [Distributor Name]
ORDER BY Total_Profit DESC;
SELECT [Manufacturer Name],
SUM([Margin-%]) AS Total_Profit
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold'
GROUP BY [Manufacturer Name]
ORDER BY Total_Profit DESC;
SELECT [Car Type],
SUM([Margin-%]) AS Total_Profit
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold'
GROUP BY [Car Type]
ORDER BY Total_Profit DESC;
SELECT [Energy],
SUM([Margin-%]) AS Total_Profit
FROM [used_car_project].[dbo].[used_car_sales$]
WHERE [Car Sale Status] = 'Sold'
GROUP BY [Energy]
ORDER BY Total_Profit DESC;
SELECT [Location],
COUNT(*) AS Number_Of_Cars
FROM [used_car_project].[dbo].[used_car_sales$]
GROUP BY [Location]
ORDER BY Number_Of_Cars DESC;
SELECT [Manufactured Year],
COUNT(*) AS Number_Of_Cars
FROM [used_car_project].[dbo].[used_car_sales$]
GROUP BY [Manufactured Year]
ORDER BY Number_Of_Cars DESC;
select top 10*
FROM [used_car_project].[dbo].[used_car_sales$]
order by [Sold Price-$]desc
select top 5*
FROM [used_car_project].[dbo].[used_car_sales$]
where [Car Sale Status]='sold'
order by[Sold Price-$]asc
select distinct [Energy]
FROM [used_car_project].[dbo].[used_car_sales$];
select*
FROM [used_car_project].[dbo].[used_car_sales$]
where [Sold Price-$] between 6000 and 8000;
select*
FROM [used_car_project].[dbo].[used_car_sales$]
where [Energy] in ('Hybrid','Electric');
select [Car Type],
sum ([Margin-%]) as Total_profit
FROM [used_car_project].[dbo].[used_car_sales$]
where [Car Sale Status] = 'Sold'
group by [Car Type]
having sum ([Margin-%]) >10
order by Total_Profit desc;