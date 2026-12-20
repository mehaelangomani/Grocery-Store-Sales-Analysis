
from flask import Flask, jsonify, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "sales.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "Backend is running"})


@app.route("/api/summary")
def summary():
    conn = get_db_connection()
    result = conn.execute("""
        SELECT
            COUNT(*) AS total_transactions,
            ROUND(SUM(total), 2) AS total_sales,
            ROUND(AVG(rating), 2) AS average_rating,
            ROUND(SUM(gross_income), 2) AS gross_income
        FROM sales
    """).fetchone()
    conn.close()
    return jsonify(dict(result))


@app.route("/api/sales-by-branch")
def sales_by_branch():
    conn = get_db_connection()
    rows = conn.execute("""
        SELECT branch, ROUND(SUM(total), 2) AS total_sales
        FROM sales
        GROUP BY branch
        ORDER BY total_sales DESC
    """).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/sales-by-product-line")
def sales_by_product_line():
    conn = get_db_connection()
    rows = conn.execute("""
        SELECT product_line, ROUND(SUM(total), 2) AS total_sales
        FROM sales
        GROUP BY product_line
        ORDER BY total_sales DESC
    """).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/payment-methods")
def payment_methods():
    conn = get_db_connection()
    rows = conn.execute("""
        SELECT payment, COUNT(*) AS transactions,
               ROUND(SUM(total), 2) AS total_sales
        FROM sales
        GROUP BY payment
        ORDER BY transactions DESC
    """).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/gross-income-by-city")
def gross_income_by_city():
    conn = get_db_connection()
    rows = conn.execute("""
        SELECT city, ROUND(SUM(gross_income), 2) AS gross_income
        FROM sales
        GROUP BY city
        ORDER BY gross_income DESC
    """).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    app.run(debug=True, port=5000)
