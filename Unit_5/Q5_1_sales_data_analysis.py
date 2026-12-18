# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-01-01", periods=15).astype(str),
    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics", "Food",
                 "Clothing", "Electronics", "Food", "Clothing", "Electronics",
                 "Food", "Clothing", "Electronics", "Food", "Clothing"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Oil",
                "Jeans", "Tablet", "Wheat", "Shoes", "Watch",
                "Milk", "Jacket", "Camera", "Sugar", "Bag"],
    "Units_Sold": [2, 5, 10, 1, np.nan, 3, 2, 8, 4, 1, 6, 2, 1, 7, 3],
    "Unit_Price": [15000, 800, 60, 50000, 120, 1200, 18000, 55,
                   1500, 5000, 50, 2500, 22000, 45, 900]
}

df = pd.DataFrame(data)
df.loc[2, "Region"] = np.nan
df.loc[5, "Unit_Price"] = np.nan

# Add two duplicate rows intentionally.
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original DataFrame:\\n", df)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic: aligned indexes are used to calculate sales.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\\nCleaned DataFrame:\\n", df)
print("\\nUsing loc (first five rows):\\n", df.loc[0:4])
print("\\nUsing iloc (first three rows):\\n", df.iloc[0:3])

print("\\nRegion-wise summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\\nCategory-wise summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\\nDescription:")
print(df.describe())
