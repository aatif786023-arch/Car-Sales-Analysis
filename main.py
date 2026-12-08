
import pandas as pd
import subprocess
import sys

print("\n===================================")
print("       CAR SALES ANALYSIS")
print("===================================")

# STEP 1: Dataset Exploration
print("\nSTEP 1: DATASET EXPLORATION")

df = pd.read_csv("car_sales.csv")

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nFirst 5 Records:")
print(df.head())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nUnique Values:")
print(df.nunique())

print("\nDATASET EXPLORATION COMPLETED!")

# STEP 2: Data Cleaning
print("\nSTEP 2: DATA CLEANING")
subprocess.run([sys.executable, "data_cleaning.py"], check=True)

# STEP 3: Exploratory Data Analysis
print("\nSTEP 3: EXPLORATORY DATA ANALYSIS")
subprocess.run([sys.executable, "eda.py"], check=True)

print("\n===================================")
print("   CAR SALES PROJECT COMPLETED!")
print("===================================")

# Generate all ten requested chart files
print("\nSTEP 4: VISUALIZATIONS")
subprocess.run([sys.executable, "visualization.py"], check=True)

# Generate PDF, executive summary, insights and statistical summary
print("\nSTEP 5: AUTOMATIC REPORTS")
subprocess.run([sys.executable, "report_generation.py"], check=True)
