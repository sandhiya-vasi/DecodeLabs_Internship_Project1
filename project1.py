#  DecodeLabs Internship Project 1
# Task: Data Cleaning & Preparation
# Author: Sandhiya

import pandas as pd

#  Load Dataset directly from Google Sheets (CSV export link)
sheet_url = "https://docs.google.com/spreadsheets/d/1N4-eLmaH5I2oNfUTh-qppwjMmC0Ktqhh/export?format=csv"
df = pd.read_csv(sheet_url)

print("🔍 Raw Dataset Preview:")
print(df.head())

# Handle Missing Values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col].fillna(df[col].median(), inplace=True)
    else:
        df[col].fillna(df[col].mode()[0], inplace=True)

print("\n✅ Missing values handled.")

# Remove Duplicates
df.drop_duplicates(inplace=True)
print("\n✅ Duplicates removed.")

# Correct Data Formats
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.strftime("%Y-%m-%d")

for col in df.select_dtypes(include=["object","string"]).columns:
    df[col] = df[col].astype(str).str.strip().str.title()

print("\n✅ Formatting corrected.")

# Save Cleaned Dataset
df.to_csv("cleaned_data.csv", index=False)
print("\n🎉 Cleaned dataset saved as 'cleaned_data.csv'")
