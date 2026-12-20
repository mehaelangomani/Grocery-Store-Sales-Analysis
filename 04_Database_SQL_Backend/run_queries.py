
import sqlite3

conn = sqlite3.connect("database/sales.db")

with open("database/queries.sql", "r") as file:
    sql = file.read()

queries = sql.split(";")

for i, query in enumerate(queries, 1):
    if query.strip():
        print(f"\nQUERY {i}")
        print("-" * 40)

        result = conn.execute(query).fetchall()

        for row in result:
            print(row)

conn.close()
