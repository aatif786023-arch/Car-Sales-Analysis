# Project 12: Car Sales Analysis

- car_sales.csv is the source dataset; cleaned_car_sales.csv is its cleaned version.
- Car_Sales_Analysis_SQL.sql contains all 10 rubric queries for SQLite 3.25+.
- data_cleaning.py, eda.py and visualization.py perform cleaning, EDA and the ten required charts.
- report_generation.py creates reports/Executive_Summary.md, Business_Insights_Report.md, Statistical_Summary.csv and Car_Sales_Analysis_Report.pdf with charts.
- visualizations/ contains all ten chart files.
- Car_Sales_Analysis.pbix is the Power BI report. Inspection found one page and four card visuals; five more dashboard pages and two KPI cards remain.

Run from this directory with Python dependencies installed: python main.py
Dependencies: pandas, numpy, matplotlib, seaborn, reportlab.
SQL assumes the CSV is loaded into SQLite database file car_sales.db, table car_sales_analysis_dataset.

Data quality: raw CSV has 1,208 rows, 8 exact duplicate rows, and 8 missing values each in Fuel_Type, Mileage_KMPL and Region. Cleaning removes duplicates and fills numeric gaps with medians and categorical gaps with modes. Review imputation assumptions before business use.
