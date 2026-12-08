-- Project 12: Car Sales Analysis; SQLite 3.25+, source fields match car_sales.csv.
-- 1. Total sales and revenue
SELECT COUNT(*) AS sale_records, SUM(Units_Sold) AS total_cars_sold, SUM(Revenue_INR) AS total_revenue_inr FROM car_sales_analysis_dataset;
-- 2. Top-selling brands
SELECT Brand, SUM(Units_Sold) AS total_units_sold FROM car_sales_analysis_dataset GROUP BY Brand ORDER BY total_units_sold DESC;
-- 3. Average selling price
SELECT ROUND(AVG(Selling_Price_INR),2) AS average_selling_price_inr FROM car_sales_analysis_dataset;
-- 4. Fuel type distribution
SELECT Fuel_Type, COUNT(*) AS sale_records, SUM(Units_Sold) AS total_units_sold,
 ROUND(100.0*SUM(Units_Sold)/NULLIF((SELECT SUM(Units_Sold) FROM car_sales_analysis_dataset),0),2) AS sales_share_pct
FROM car_sales_analysis_dataset GROUP BY Fuel_Type ORDER BY total_units_sold DESC;
-- 5. Transmission counts
SELECT Transmission, SUM(Units_Sold) AS total_units_sold FROM car_sales_analysis_dataset GROUP BY Transmission ORDER BY total_units_sold DESC;
-- 6. Top-selling models
SELECT Brand, Model, SUM(Units_Sold) AS total_units_sold FROM car_sales_analysis_dataset GROUP BY Brand,Model ORDER BY total_units_sold DESC;
-- 7. Regional sales
SELECT Region, SUM(Units_Sold) AS total_units_sold, SUM(Revenue_INR) AS total_revenue_inr FROM car_sales_analysis_dataset GROUP BY Region ORDER BY total_units_sold DESC;
-- 8. Rank brands by revenue
SELECT Brand, SUM(Revenue_INR) AS total_revenue_inr, DENSE_RANK() OVER(ORDER BY SUM(Revenue_INR) DESC) AS revenue_rank
FROM car_sales_analysis_dataset GROUP BY Brand ORDER BY revenue_rank;
-- 9. Average mileage by brand
SELECT Brand, ROUND(AVG(Mileage_KMPL),2) AS average_mileage_kmpl FROM car_sales_analysis_dataset GROUP BY Brand ORDER BY average_mileage_kmpl DESC;
-- 10. Premium vehicles: top quartile by selling price
WITH priced AS (
 SELECT Brand,Model,Selling_Price_INR,Region,Fuel_Type,Transmission,NTILE(4) OVER(ORDER BY Selling_Price_INR) AS price_quartile
 FROM car_sales_analysis_dataset WHERE Selling_Price_INR IS NOT NULL
)
SELECT Brand,Model,Selling_Price_INR,Region,Fuel_Type,Transmission FROM priced WHERE price_quartile=4 ORDER BY Selling_Price_INR DESC;
