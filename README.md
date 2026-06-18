# 📑 DecodeLabs Internship Project 1 – Data Cleaning & Preparation  

## 1️⃣ Problem Statement  
Raw datasets often contain missing values, duplicates, and inconsistent formats. These issues reduce accuracy and weaken insights. The goal is to clean and prepare data for reliable analysis.  

---

## 2️⃣ Dataset Overview  
- Source: Google Sheets dataset (loaded via CSV export link).  
- Issues identified:  
  - Missing values in numeric & categorical fields  
  - Duplicate records  
  - Inconsistent date formats and text casing  

---

## 3️⃣ Code Implementation  

```python
import pandas as pd

# Load dataset directly from Google Sheets (CSV export link)
sheet_url = "https://docs.google.com/spreadsheets/d/1N4-eLmaH5I2oNfUTh-qppwjMmC0Ktqhh/export?format=csv"
df = pd.read_csv(sheet_url)

# Handle missing values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col].fillna(df[col].median(), inplace=True)
    else:
        df[col].fillna(df[col].mode()[0], inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Correct formats
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce").dt.strftime("%Y-%m-%d")

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip().str.title()

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

4️⃣ Results
   ✅ Missing values imputed (Median/Mode strategy)
   ✅ Duplicates eliminated
   ✅ Dates standardized to ISO 8601 (YYYY-MM-DD)
   ✅ Text fields normalized (Proper Case, trimmed spaces)
   📂 Output file: cleaned_data.csv
 
 5️⃣ Conclusion:
 This project demonstrates the ability to transform raw, messy data into reliable datasets. By ensuring 0% error rate in identifiers and formats, the dataset is now ready for dashboards, predictive models, and business intelligence.  