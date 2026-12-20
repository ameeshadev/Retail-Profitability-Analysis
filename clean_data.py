
import pandas as pd

# Step 1: Load raw dataset
df = pd.read_csv("retail-sales-raw.csv")

# Step 2: Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Step 3: Dataset information
print("\nDataset Information:")
df.info()

# Step 4: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 5: Fill missing unit_price with median
df["unit_price"] = df["unit_price"].fillna(
    df["unit_price"].median()
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Step 6: Check duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Step 7: Remove duplicate records
df = df.drop_duplicates()

print("\nRows After Removing Duplicates:")
print(len(df))

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# Step 8: Calculate sales excluding returned orders
df["total_sales"] = (
    df["quantity"] * df["unit_price"] * (1 - df["returned"])
)

# Step 9: Calculate total cost
df["total_cost"] = df["quantity"] * df["unit_cost"]

# Step 10: Calculate profit
df["profit"] = df["total_sales"] - df["total_cost"]

# Step 11: Display financial summary
print("\n--- Retail Profitability Summary ---")
print("Total Sales:", df["total_sales"].sum())
print("Total Cost:", df["total_cost"].sum())
print("Total Profit:", df["profit"].sum())

# Step 12: Calculate profit margin
total_sales = df["total_sales"].sum()
total_profit = df["profit"].sum()

if total_sales > 0:
    profit_margin = (total_profit / total_sales) * 100
    print("Profit Margin:", round(profit_margin, 2), "%")

# Step 13: Save cleaned dataset
df.to_csv("retail-sales-cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
# Region-wise sales analysis
region_sales = df.groupby("region")["total_sales"].sum()

print("\n--- Region-wise Sales ---")
print(region_sales)
# Category-wise profit analysis
category_profit = df.groupby("category")["profit"].sum()

print("\n--- Category-wise Profit ---")
print(category_profit)
print("\nAll Categories:")
print(df["category"].value_counts())

print("\nCategory-wise Total Profit:")
print(df.groupby("category")["profit"].sum())
print("\n--- Category-wise Analysis ---")

category_analysis = df.groupby("category").agg(
    total_sales=("total_sales", "sum"),
    total_cost=("total_cost", "sum"),
    total_profit=("profit", "sum"),
    total_orders=("order_id", "count")
)

print(category_analysis)
print(category_analysis.to_string())
print("\nAll category names:")
print(df["category"].value_counts(dropna=False))

print("\nTotal profit:")
print(df["profit"].sum())

print("\nCategory-wise profit total:")
print(df.groupby("category")["profit"].sum().sum())
# Region-wise profit analysis
region_profit = df.groupby("region").agg(
    total_sales=("total_sales", "sum"),
    total_profit=("profit", "sum")
)

print("\n--- Region-wise Profit Analysis ---")
print(region_profit.to_string())
region_profit.to_csv("region-profit-analysis.csv")

print("\nRegion analysis saved successfully!")