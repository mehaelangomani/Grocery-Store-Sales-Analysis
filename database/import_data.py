
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "data" / "cleaned_sales.csv"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"
DB_PATH = BASE_DIR / "database" / "sales.db"

# Original CSV names mapped to SQL names
column_mapping = {
    "Invoice ID": "invoice_id",
    "Branch": "branch",
    "City": "city",
    "Customer type": "customer_type",
    "Gender": "gender",
    "Product line": "product_line",
    "Unit price": "unit_price",
    "Quantity": "quantity",
    "Tax 5%": "tax_5_percent",
    "Total": "total",
    "Date": "sale_date",
    "Time": "sale_time",
    "Payment": "payment",
    "cogs": "cogs",
    "gross margin percentage": "gross_margin_percentage",
    "gross income": "gross_income",
    "Rating": "rating"
}

# Read cleaned CSV
df = pd.read_csv(CSV_PATH)

# Check expected columns
if set(df.columns) != set(column_mapping.keys()):
    raise ValueError("CSV columns do not match the expected schema.")

# Rename columns
df = df.rename(columns=column_mapping)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)

try:
    # Create sales table
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    # Replace existing records on rerun
    conn.execute("DELETE FROM sales")

    # Insert records
    df.to_sql("sales", conn, if_exists="append", index=False)

    # Verify record count
    count = conn.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()[0]

    print("Database created successfully!")
    print("Records imported:", count)
    print("Database location:", DB_PATH)

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()
