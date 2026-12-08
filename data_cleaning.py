
import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv("car_sales.csv")

print("Original Dataset Shape:", df.shape)

# 1. Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 2. Remove Duplicate Records
df.drop_duplicates(inplace=True)

# 3. Handle Missing Numerical Values
numeric_columns = df.select_dtypes(include=np.number).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# 4. Handle Missing Categorical Values
categorical_columns = df.select_dtypes(include="object").columns

for col in categorical_columns:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])

# 5. Convert Sale_Date into Date Format
df["Sale_Date"] = pd.to_datetime(df["Sale_Date"])

# 6. Check Missing Values After Cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 7. Check Duplicates
print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())

# 8. Final Dataset Shape
print("\nCleaned Dataset Shape:")
print(df.shape)

# 9. Save Cleaned Dataset
df.to_csv("cleaned_car_sales.csv", index=False)

print("\nDATA CLEANING COMPLETED!")
