
import pandas as pd
import numpy as np

# Load Cleaned Dataset
df = pd.read_csv("cleaned_car_sales.csv")

# 1. Brand-wise Sales Analysis
print("\n========== BRAND-WISE SALES ==========")
brand_sales = df.groupby("Brand")["Units_Sold"].sum().sort_values(ascending=False)
print(brand_sales)

# 2. Fuel Type Analysis
print("\n========== FUEL TYPE ANALYSIS ==========")
fuel_analysis = df["Fuel_Type"].value_counts()
print(fuel_analysis)

# 3. Average Selling Price
print("\n========== PRICE ANALYSIS ==========")
print("Average Selling Price:", df["Selling_Price_INR"].mean())
print("Maximum Selling Price:", df["Selling_Price_INR"].max())
print("Minimum Selling Price:", df["Selling_Price_INR"].min())

# 4. Mileage Analysis
print("\n========== MILEAGE ANALYSIS ==========")
print("Average Mileage:", df["Mileage_KMPL"].mean())
print("Maximum Mileage:", df["Mileage_KMPL"].max())
print("Minimum Mileage:", df["Mileage_KMPL"].min())

# 5. Regional Sales Analysis
print("\n========== REGIONAL SALES ==========")
region_sales = df.groupby("Region")["Units_Sold"].sum().sort_values(ascending=False)
print(region_sales)

# 6. Transmission Analysis
print("\n========== TRANSMISSION ANALYSIS ==========")
print(df["Transmission"].value_counts())

# 7. Top 10 Selling Models
print("\n========== TOP SELLING MODELS ==========")
model_sales = df.groupby("Model")["Units_Sold"].sum().sort_values(ascending=False)
print(model_sales.head(10))

# 8. Total Revenue
print("\n========== REVENUE ANALYSIS ==========")
total_revenue = df["Revenue_INR"].sum()
print("Total Revenue:", total_revenue)

# 9. Brand-wise Average Price
print("\n========== BRAND-WISE AVERAGE PRICE ==========")
print(df.groupby("Brand")["Selling_Price_INR"].mean().sort_values(ascending=False))

# 10. Premium Cars Analysis
print("\n========== PREMIUM CARS ==========")
average_price = df["Selling_Price_INR"].mean()
premium_cars = df[df["Selling_Price_INR"] > average_price]
print(premium_cars[["Brand", "Model", "Selling_Price_INR"]].head(10))

# 11. BUSINESS INSIGHTS
print("\n========== BUSINESS INSIGHTS ==========")

# Top 5 Brands by Number of Cars
print("\n1. Top 5 Brands:")
print(df["Brand"].value_counts().head(5))

# Average Selling Price
print("\n2. Average Selling Price:")
print(df["Selling_Price_INR"].mean())

# Most Expensive Cars
print("\n3. Top 5 Expensive Cars:")
print(df.nlargest(5, "Selling_Price_INR")[
    ["Brand", "Model", "Selling_Price_INR"]
])

# Average Price by Brand
print("\n4. Average Price by Brand:")
print(df.groupby("Brand")["Selling_Price_INR"].mean().sort_values(ascending=False).head(5))

# Cars by Fuel Type
print("\n5. Cars by Fuel Type:")
print(df["Fuel_Type"].value_counts())

print("\n========== FINAL ANALYSIS COMPLETED! ==========")