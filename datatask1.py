# ==============================
# TASK 1: DATA WRANGLING
# ==============================

import pandas as pd

# ------------------------------
# 1. Load Dataset
# ------------------------------
df = pd.read_csv("superstore.csv",encoding="latin1")   # change file name if needed

print("✅ Dataset Loaded Successfully\n")

# ------------------------------
# 2. Basic Information
# ------------------------------
print("📊 First 5 Rows:")
print(df.head())

print("\n📊 Dataset Info:")
print(df.info())

print("\n📊 Shape of Dataset:")
print(df.shape)

print("\n📊 Column Names:")
print(df.columns)

# ------------------------------
# 3. Check Missing Values
# ------------------------------
print("\n🔍 Missing Values:")
print(df.isnull().sum())

# ------------------------------
# 4. Check Duplicates
# ------------------------------
duplicates = df.duplicated().sum()
print(f"\n🔁 Duplicate Rows: {duplicates}")

if duplicates > 0:
    df = df.drop_duplicates()
    print("✅ Duplicates Removed")

# ------------------------------
# 5. Convert Data Types
# ------------------------------
print("\n Converting Date Columns...")

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

print("Date Conversion Completed")

# ------------------------------
# 6. Feature Engineering
# ------------------------------
print("\n⚙ Creating New Features...")

# Delivery Time
df['Delivery Days'] = (df['Ship Date'] - df['Order Date']).dt.days

# Profit Ratio
df['Profit Ratio'] = df['Profit'] / df['Sales']

print(" New Columns Added")

# ------------------------------
# 7. Unique Values (Understanding Data)
# ------------------------------
print("\n Unique Categories:")
print(df['Category'].unique())

print("\n Unique Regions:")
print(df['Region'].unique())

print("\n Unique Segments:")
print(df['Segment'].unique())

# ------------------------------
# 8. Statistical Summary
# ------------------------------
print("\n Statistical Summary:")
print(df.describe())

# ------------------------------
# 9. Save Clean Dataset
# ------------------------------
df.to_csv("cleaned_superstore.csv", index=False)

print("\n Cleaned Dataset Saved as 'cleaned_superstore.csv'")

# ------------------------------
# 10. Final Message
# ------------------------------
print("\n Task 1 Completed Successfully!")