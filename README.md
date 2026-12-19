# Grocery Store Sales Analysis

A data-driven grocery store sales analysis project involving data cleaning, exploratory analysis, SQL queries, visualizations, and an interactive web dashboard.

## Project Overview

This project analyzes supermarket sales data containing 1,000 transactions and 17 columns. It explores sales performance across branches, product lines, payment methods, and cities.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Flask
- SQLite
- HTML, CSS and JavaScript

## Project Structure

```text
Grocery-Store-Sales-Analysis/
├── data/
│   ├── raw_sales.csv
│   └── cleaned_sales.csv
├── database/
│   ├── schema.sql
│   ├── queries.sql
│   ├── import_data.py
│   ├── run_queries.py
│   └── verify_db.py
├── preprocessing/
│   ├── clean_data.py
│   ├── inspect_data.py
│   └── preprocessing_report.md
├── visualizations/
│   └── create_charts.py
├── static/
│   └── charts/
├── templates/
├── presentation/
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mehaelangomani/Grocery-Store-Sales-Analysis.git
cd Grocery-Store-Sales-Analysis
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Data Preprocessing

Run the cleaning script:

```bash
python preprocessing/clean_data.py
```

The cleaned dataset is saved as:

`data/cleaned_sales.csv`

## Database Setup

Create and populate the SQLite database:

```bash
python database/import_data.py
```

Verify the database:

```bash
python database/verify_db.py
```

The database is stored at:

`database/sales.db`

## SQL Analysis

Execute the five SQL analysis queries:

```bash
python database/run_queries.py
```

The queries analyze:

1. Total sales by branch.
2. Sales by product line.
3. Average customer rating by branch.
4. Payment method distribution.
5. Gross income by city.

## Data Visualizations

Generate the four charts:

```bash
python visualizations/create_charts.py
```

The charts are saved in `static/charts/`.

- Total Sales by Branch
- Total Sales by Product Line
- Transactions by Payment Method
- Gross Income by City

See `CHART_INSIGHTS.md` for the findings.

## Running the Flask Application

Start the backend:

```bash
python app.py
```

Open:

`http://127.0.0.1:5000`

### Available API Endpoints

| Endpoint | Description |
|---|---|
| `/api/health` | Backend health check |
| `/api/summary` | Overall sales summary |
| `/api/sales-by-branch` | Sales by branch |
| `/api/sales-by-product-line` | Sales by product line |
| `/api/payment-methods` | Payment method statistics |
| `/api/gross-income-by-city` | Gross income by city |

## Key Findings

- Branch C recorded the highest total sales.
- Food and beverages generated the highest product-line sales.
- Ewallet was the most frequently used payment method.
- Naypyitaw recorded the highest gross income.

## Team Project

This project was developed collaboratively as part of the Foundations of Data Engineering (FDE) coursework.

## Project Status

The data cleaning, SQLite database, SQL analysis, Flask API and four visualizations have been completed. The frontend dashboard and final project deliverables are being integrated.