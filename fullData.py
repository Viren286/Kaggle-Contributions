import os
import sys

import pandas as pd

# Usage: python fullData.py [input.csv]
# Defaults to the raw NIFTY 50 export; pass another path to sort a different file.
INPUT_FILE = sys.argv[1] if len(sys.argv) > 1 else "NIFTY50_FULL_2000_2025.csv"

# Check if file exists
if not os.path.exists(INPUT_FILE):
    print(f"❌ File '{INPUT_FILE}' not found!")
    print("📌 Pass the path to your CSV, e.g.  python fullData.py my_data.csv")
    print(f"📁 Current directory: {os.getcwd()}")
    sys.exit(1)

# Load the data
print(f"📊 Loading {INPUT_FILE}...")
df = pd.read_csv(INPUT_FILE)

# Remove leading/trailing spaces from all column names
df.columns = df.columns.str.strip()

print(f"✅ Loaded {len(df)} records")
print(f"📋 Columns: {df.columns.tolist()}")
print(f"📅 Sample dates: {df['Date'].head().tolist()}")

# Convert Date to datetime - Try multiple formats
print("\n🔄 Converting dates...")

# List of possible date formats
date_formats = [
    "%d-%b-%Y",      # 01-Jan-2019
    "%d-%m-%Y",      # 01-01-2019
    "%Y-%m-%d",      # 2019-01-01
    "%d/%m/%Y",      # 01/01/2019
    "%m/%d/%Y",      # 01/01/2019 (US format)
    "%d-%m-%y",      # 01-01-19
    "%Y-%m-%d %H:%M:%S",  # 2019-01-01 00:00:00
    "%d-%b-%y",      # 01-Jan-19
]

# Try each format
converted = False
for date_format in date_formats:
    try:
        df["Date"] = pd.to_datetime(df["Date"], format=date_format)
        print(f"✅ Successfully parsed dates using format: {date_format}")
        converted = True
        break
    except (ValueError, TypeError):
        continue

# If none of the formats worked, try auto-detection
if not converted:
    try:
        df["Date"] = pd.to_datetime(df["Date"])
        print("✅ Successfully parsed dates using auto-detection")
        converted = True
    except Exception as e:
        print(f"❌ Could not parse dates: {e}")
        print("📌 Please check the date format in your CSV file")
        sys.exit(1)

# Sort by date and drop exact duplicate rows (same day exported twice)
before = len(df)
df = df.sort_values(by="Date").drop_duplicates()
if len(df) < before:
    print(f"🧹 Removed {before - len(df)} duplicate rows")

# Save to text file (with formatted dates)
print("\n💾 Saving sorted data...")
with open("sorted_data.txt", "w", encoding="utf-8") as f:
    f.write(" " + df.to_string(index=False))

# Also save as CSV with sorted data
df["Date"] = df["Date"].dt.strftime("%d-%b-%Y")
df.to_csv("NIFTY_DATA_SORTED.csv", index=False)

print("\n✅ Files saved:")
print(f"   - sorted_data.txt (human-readable)")
print(f"   - NIFTY_DATA_SORTED.csv (CSV format)")

# Display basic info
print("\n" + "="*60)
print("📊 Data Summary:")
print("="*60)
print(f"Total Records: {len(df)}")
print(f"Date Range: {df['Date'].iloc[0]} to {df['Date'].iloc[-1]}")
print("\nFirst 5 rows:")
print(df.head())
print("\nLast 5 rows:")
print(df.tail())

# Basic statistics if numeric columns exist
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
if len(numeric_cols) > 0:
    print("\n📈 Statistics:")
    print(df[numeric_cols].describe().round(2))
