
import pandas as pd

# 1. Load the original dataset
df = pd.read_csv("data/raw_sales.csv")

# Store the original number of records
original_rows = len(df)

print("Original rows:", original_rows)

# 2. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include=["str", "object"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# 3. Convert Date into datetime format
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

# 4. Standardize Time into HH:MM:SS format
df["Time"] = pd.to_datetime(
    df["Time"],
    format="%H:%M",
    errors="coerce"
).dt.strftime("%H:%M:%S")

# 5. Check for invalid dates and times
invalid_dates = df["Date"].isna().sum()
invalid_times = df["Time"].isna().sum()

print("Invalid dates:", invalid_dates)
print("Invalid times:", invalid_times)

# Stop if invalid dates or times are found
if invalid_dates > 0 or invalid_times > 0:
    raise ValueError("Invalid date or time values found.")

# 6. Remove duplicate rows if any exist
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("Duplicate rows removed:", duplicates)

# 7. Save the cleaned dataset
df.to_csv("data/cleaned_sales.csv", index=False)

# 8. Display cleaning results
print("\nCleaning completed!")
print("Original rows:", original_rows)
print("Cleaned rows:", len(df))
print("Total columns:", len(df.columns))
print("Cleaned dataset saved successfully!")
