import pandas as pd

# Load the original sales dataset
df = pd.read_csv("data/raw_sales.csv")

# Display dataset information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nFirst Five Records:")
print(df.head())


# Check date and time formats
print("\nDate Samples:")
print(df["Date"].head())

print("\nTime Samples:")
print(df["Time"].head())

# Check unique category values
print("\nUnique Branches:")
print(df["Branch"].unique())

print("\nUnique Cities:")
print(df["City"].unique())

print("\nUnique Customer Types:")
print(df["Customer type"].unique())

print("\nUnique Product Lines:")
print(df["Product line"].unique())

print("\nUnique Payment Methods:")
print(df["Payment"].unique())

# Summary of numerical columns
print("\nNumerical Data Summary:")
print(df.describe())

# Test date conversion
dates = pd.to_datetime(
    df["Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

print("\nInvalid Dates:", dates.isna().sum())

# Test time conversion
times = pd.to_datetime(
    df["Time"],
    format="%H:%M",
    errors="coerce"
)

print("Invalid Times:", times.isna().sum())

print("Date Range:", dates.min(), "to", dates.max())

# Check for potential outliers using IQR method

numeric_columns = [
    "Unit price",
    "Quantity",
    "Tax 5%",
    "Total",
    "cogs",
    "gross margin percentage",
    "gross income",
    "Rating"
]
print("\nOutlier Analysis:")

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"{column}: {len(outliers)} potential outliers")

# Display transactions with unusually high total sales

Q1 = df["Total"].quantile(0.25)
Q3 = df["Total"].quantile(0.75)
IQR = Q3 - Q1

upper_limit = Q3 + (1.5 * IQR)

high_sales = df[df["Total"] > upper_limit]

print("\nPotential High-Sales Transactions:")

print(high_sales[
    ["Invoice ID", "Unit price", "Quantity",
     "Tax 5%", "Total", "cogs", "gross income"]
])

print("\nNumber of high-sales transactions:", len(high_sales))



# Verify the cleaned dataset
cleaned_df = pd.read_csv(
    "data/cleaned_sales.csv",
    parse_dates=["Date"]
)

print("\nCLEANED DATASET VERIFICATION")
print("Rows:", len(cleaned_df))
print("Columns:", len(cleaned_df.columns))
print("Date data type:", cleaned_df["Date"].dtype)

print("\nCleaned Date Samples:")
print(cleaned_df["Date"].head())

print("\nCleaned Time Samples:")
print(cleaned_df["Time"].head())