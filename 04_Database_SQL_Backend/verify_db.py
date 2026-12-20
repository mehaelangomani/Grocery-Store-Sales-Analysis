import sqlite3

conn = sqlite3.connect("database/sales.db")

# Check total records
count = conn.execute(
    "SELECT COUNT(*) FROM sales"
).fetchone()[0]

print("Total records:", count)

# Check table columns
columns = conn.execute(
    "PRAGMA table_info(sales)"
).fetchall()

print("\nTable columns:")

for col in columns:
    print(col[1], "-", col[2])

# Display first 5 records
print("\nFirst 5 records:")

rows = conn.execute(
    "SELECT * FROM sales LIMIT 5"
).fetchall()

for row in rows:
    print(row)

conn.close()