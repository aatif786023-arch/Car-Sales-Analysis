
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("cleaned_car_sales.csv")

# Create folder
os.makedirs("visualizations", exist_ok=True)

sns.set_style("whitegrid")

# 1. Brand-wise sales
brand_sales = df.groupby("Brand")["Units_Sold"].sum().sort_values(ascending=False)
plt.figure(figsize=(12, 6))
sns.barplot(x=brand_sales.index, y=brand_sales.values)
plt.title("Brand-wise Car Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/brand_sales.png")
plt.close()

# 2. Fuel distribution
plt.figure(figsize=(8, 8))
df["Fuel_Type"].value_counts().plot.pie(autopct="%1.1f%%")
plt.title("Fuel Type Distribution")
plt.ylabel("")
plt.savefig("visualizations/fuel_distribution.png")
plt.close()

# 3. Price distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["Selling_Price_INR"], bins=30, kde=True)
plt.title("Selling Price Distribution")
plt.savefig("visualizations/price_distribution.png")
plt.close()

# 4. Mileage distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["Mileage_KMPL"], bins=30, kde=True)
plt.title("Mileage Distribution")
plt.savefig("visualizations/mileage_histogram.png")
plt.close()

# 5. Transmission count
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="Transmission")
plt.title("Transmission Distribution")
plt.savefig("visualizations/transmission_count.png")
plt.close()

# 6. Regional sales
region_sales = df.groupby("Region")["Units_Sold"].sum()
plt.figure(figsize=(10, 6))
sns.barplot(x=region_sales.index, y=region_sales.values)
plt.title("Regional Sales")
plt.savefig("visualizations/regional_sales.png")
plt.close()

# 7. Price vs mileage
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="Mileage_KMPL", y="Selling_Price_INR", hue="Fuel_Type")
plt.title("Price vs Mileage")
plt.savefig("visualizations/price_vs_mileage.png")
plt.close()

# 8. Price boxplot
plt.figure(figsize=(8, 6))
sns.boxplot(y=df["Selling_Price_INR"])
plt.title("Selling Price Boxplot")
plt.savefig("visualizations/price_boxplot.png")
plt.close()

# 9. Correlation heatmap
plt.figure(figsize=(10, 7))
numeric_df = df.select_dtypes(include="number")
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

# 10. Pairplot
pair_data = df[["Selling_Price_INR", "Mileage_KMPL", "Odometer_KM", "Year"]]
pair_plot = sns.pairplot(pair_data)
pair_plot.fig.suptitle("Car Sales Pair Plot", y=1.02)
pair_plot.savefig("visualizations/pair_plot.png")
plt.close()

print("SUCCESS! ALL 10 CHARTS HAVE BEEN SAVED.")
print("Check the visualizations folder in your project.")
