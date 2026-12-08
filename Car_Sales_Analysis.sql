SHOW DATABASES;

USE car_sales_db;

SELECT COUNT(*)
FROM car_sales_analysis_dataset;

SELECT *
FROM car_sales_analysis_dataset
LIMIT 10;

-- Query 1: Total number of car sales
-- Question: How many cars are recorded in the dataset?
SELECT COUNT(*) AS Total_Car_Sales
FROM car_sales_analysis_dataset;

-- Query 2: Find all unique car brands
-- Question: Which different brands are available in the dataset?
SELECT DISTINCT Brand
FROM car_sales_analysis_dataset
ORDER BY Brand;

-- Query 3: Find the best-selling brand
-- Question: Which brand has the highest number of sales?
SELECT
    Brand,
    SUM(Units_Sold) AS Total_Units_Sold
FROM car_sales_analysis_dataset
GROUP BY Brand
ORDER BY Total_Units_Sold DESC
LIMIT 1;

-- Query 4: Average Selling Price
SELECT
    ROUND(AVG(Selling_Price_INR), 2) AS Average_Selling_Price
FROM car_sales_analysis_dataset;

-- Query 5: Sales by Fuel Type
-- Question: Which fuel type has the highest sales?
SELECT
    Fuel_Type,
    SUM(Units_Sold) AS Total_Units_Sold
FROM car_sales_analysis_dataset
GROUP BY Fuel_Type
ORDER BY Total_Units_Sold DESC;

-- Query 6: Sales by Transmission
-- Question: Which transmission type is more popular?
SELECT
    Transmission,
    SUM(Units_Sold) AS Total_Units_Sold
FROM car_sales_analysis_dataset
GROUP BY Transmission
ORDER BY Total_Units_Sold DESC;

-- Query 7: Sales by Region
-- Question: Which region has the highest car sales?

SELECT
    Region,
    SUM(Units_Sold) AS Total_Units_Sold
FROM car_sales_analysis_dataset
GROUP BY Region
ORDER BY Total_Units_Sold DESC;

-- Query 8: Top 5 Best-Selling Car Models
SELECT
    Model,
    SUM(Units_Sold) AS Total_Units_Sold
FROM car_sales_analysis_dataset
GROUP BY Model
ORDER BY Total_Units_Sold DESC
LIMIT 5;

-- Query 9: Total Revenue by Brand
SELECT
    Brand,
    SUM(Revenue_INR) AS Total_Revenue
FROM car_sales_analysis_dataset
GROUP BY Brand
ORDER BY Total_Revenue DESC;

-- Query 10: Average Mileage by Brand
SELECT
    Brand,
    ROUND(AVG(Mileage_KMPL), 2) AS Average_Mileage
FROM car_sales_analysis_dataset
GROUP BY Brand
ORDER BY Average_Mileage DESC;