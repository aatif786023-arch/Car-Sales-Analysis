# Power BI Build Guide

The existing PBIX package has one page named Page 1 and four card visuals. The six requested report pages and all six required KPIs are not yet present. Open Car_Sales_Analysis.pbix in Power BI Desktop, use the cleaned dataset, rename the current page to Car Sales Dashboard, then add Brand Performance Dashboard, Regional Sales Analysis, Fuel Type Dashboard, Price Analysis, and Vehicle Performance Dashboard.

Suggested KPI measures (adjust the table name to match the imported model):

- Total Cars Sold: SUM(Cars[Units_Sold])
- Total Revenue: SUM(Cars[Revenue_INR])
- Average Selling Price: AVERAGE(Cars[Selling_Price_INR])
- Average Mileage: AVERAGE(Cars[Mileage_KMPL])
- Best Selling Brand: brand with the largest sum of Units_Sold
- Most Popular Fuel Type: fuel type with the largest sum of Units_Sold

Include the six KPI cards on the Car Sales Dashboard. Use slicers for date, brand, fuel type, region and transmission, and apply them consistently across pages.

Suggested page content: overall sales and trends; brand sales/revenue and models; units and revenue by region; fuel mix and revenue; price distribution and premium vehicles; mileage, transmission and price-versus-mileage. Save and reopen the PBIX in Power BI Desktop to confirm all pages and measures persist.
