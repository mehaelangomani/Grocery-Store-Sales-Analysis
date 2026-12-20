# Grocery Store Sales Analysis

A data-driven grocery store sales analysis project involving data cleaning, exploratory data analysis, SQL queries, data visualizations, and an interactive web dashboard.

## 1. Project Overview

This project analyzes supermarket sales data containing **1,000 transactions and 17 columns**. The objective is to understand sales performance and identify patterns across different branches, product lines, payment methods, and cities.

The project combines Python-based data processing, SQLite database analysis, data visualizations, and a Flask-powered interactive dashboard to present meaningful business insights.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and backend development |
| Pandas | Data cleaning and manipulation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Flask | Web application and API |
| SQLite | Database management and SQL analysis |
| HTML | Dashboard structure |
| CSS | Dashboard styling and animations |
| JavaScript | Dynamic dashboard functionality |

## 3. Project Structure

```text
Grocery-Store-Sales-Analysis/
│
├── data/
│   ├── raw_sales.csv
│   └── cleaned_sales.csv
│
├── database/
│   ├── schema.sql
│   ├── queries.sql
│   ├── import_data.py
│   ├── run_queries.py
│   └── verify_db.py
│   
│
├── preprocessing/
│   ├── clean_data.py
│   ├── inspect_data.py
│   └── preprocessing_report.md
│
├── visualizations/
│   └── create_charts.py
│
├── static/
│   ├── charts/
│   │   ├── gross_income_by_city.png
│   │   ├── sales_by_branch.png
│   │   ├── sales_by_product_line.png
│   │   └── transactions_by_payment.png
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── presentation/
│   └── Grocery_Store_Sales_Analysis_Final.pptx
├── app.py
├── requirements.txt
├── CHART_INSIGHTS.md
└── README.md
```

## 4. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/mehaelangomani/Grocery-Store-Sales-Analysis.git
cd Grocery-Store-Sales-Analysis
```

### Step 2: Create a Virtual Environment

For Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Data Preprocessing

The raw supermarket sales dataset is processed using Python and Pandas.

### Dataset Source

- Dataset: Supermarket Sales
- Original source: Kaggle
- Original uploader: Aung Pyae
- Download source: GitHub mirror
- GitHub repository: https://github.com/deepakorani/Supermarket-Sales-Kaggle-Dataset

The dataset contains 1,000 transactions and 17 columns.

Run the preprocessing script:

```bash
python preprocessing/clean_data.py
```

The cleaned dataset is saved as:

`data/cleaned_sales.csv`

The cleaned dataset is used for the subsequent database analysis and dashboard.

## 6. Database Setup

The project uses SQLite to store and analyze the cleaned sales data.

### Create and Populate the Database

```bash
python database/import_data.py
```

### Verify the Database

```bash
python database/verify_db.py
```

The database is stored at:

`database/sales.db`

## 7. SQL Analysis

Execute the SQL analysis queries using:

```bash
python database/run_queries.py
```

The project includes five SQL analysis queries:

1. Total sales by branch.
2. Sales by product line.
3. Average customer rating by branch.
4. Payment method distribution.
5. Gross income by city.

These queries help identify sales trends and compare business performance across different categories.

## 8. Data Visualizations

The project generates four visualizations using Python.

Run:

```bash
python visualizations/create_charts.py
```

The generated charts are stored in `static/charts/`.

| Visualization | Purpose |
|---|---|
| Total Sales by Branch | Compares sales performance across branches |
| Total Sales by Product Line | Identifies the highest-performing product categories |
| Transactions by Payment Method | Compares customer payment preferences |
| Gross Income by City | Examines gross income across different cities |

Refer to `CHART_INSIGHTS.md` for the key findings from the visualizations.

## 9. Interactive Web Dashboard

The project includes an interactive dashboard developed using HTML, CSS, JavaScript, and Flask.

The dashboard provides:

- Overview of the project's objectives.
- Key performance indicators (KPIs).
- Total transactions, sales, gross income, and average customer rating.
- Sales analysis across branches and product lines.
- Payment method distribution.
- Gross income comparison across cities.
- Business insights based on the analysis.
- Dataset information and methodology.
- Responsive layout, navigation, and interactive hover effects.

The dashboard retrieves summary information from the Flask API and displays the results dynamically.

## 10. Running the Flask Application

Start the Flask application:

```bash
python app.py
```

## Live Demo

Access the deployed Grocery Store Sales Analysis dashboard:

https://grocery-store-sales-analysis-1.onrender.com/

### Available API Endpoints

| Endpoint | Description |
|---|---|
| `/api/health` | Backend health check |
| `/api/summary` | Overall sales summary |
| `/api/sales-by-branch` | Sales by branch |
| `/api/sales-by-product-line` | Sales by product line |
| `/api/payment-methods` | Payment method statistics |
| `/api/gross-income-by-city` | Gross income by city |

## 11. Key Findings

The analysis identified the following findings:

- **Branch C** recorded the highest total sales of ₹110,568.71.
- **Food and Beverages** generated the highest product-line sales of ₹56,144.84.
- **Ewallet** was the most frequently used payment method, with 345 transactions.
- **Naypyitaw** recorded the highest gross income of ₹5,265.18.

### Overall Dataset Summary

| Metric | Value |
|---|---:|
| Total Transactions | 1,000 |
| Total Sales | ₹322,966.75 |
| Gross Income | ₹15,379.37 |
| Average Customer Rating | 6.97 |

## 12. Team Contributions

This project was completed collaboratively by four team members as part of the Foundations of Data Engineering (FDE) mini-project.

### Individual Contribution: Member 1 (Meha E)

- Managed the overall project repository and folder structure.
- Designed and implemented the SQLite database.
- Imported the cleaned dataset into the database.
- Developed and executed SQL queries for data analysis.
- Implemented Flask backend API endpoints.
- Integrated the database and backend components.
- Coordinated final project packaging and submission.

### Individual Contribution: Member 2 (Sweenija G)

- Collected and examined the supermarket sales dataset.
- Inspected the dataset for missing values, duplicates and inconsistencies.
- Performed data cleaning and preprocessing using Python and Pandas.
- Standardized date and time formats.
- Validated the cleaned dataset.
- Prepared the cleaned CSV file and preprocessing report.

### Individual Contribution: Member 3 (Devarshini N)

- Performed exploratory data analysis on the cleaned dataset.
- Analysed sales trends across branches and product lines.
- Created data visualizations using Python libraries.
- Developed at least four charts to represent important sales metrics.
- Interpreted visualization results and identified key findings.
- Documented the analytical insights for the project.

### Individual Contribution: Member 4 (Jeshvitha K)

- Developed the frontend dashboard and its overall layout.
- Connected dashboard KPI components to Flask APIs using JavaScript fetch requests and JSON responses.
- Displayed key performance indicators and data visualizations.
- Implemented navigation, responsive styling, hover effects and interactive elements.
- Added project overview, dataset information, chart descriptions, methodology and data source information to the dashboard.
- Prepared the project presentation and documentation.

## 13. Project Status

The following project components have been implemented:

- Data inspection and preprocessing.
- Cleaned dataset generation.
- SQLite database creation and verification.
- SQL analysis queries.
- Four data visualizations.
- Flask backend and API endpoints.
- Interactive frontend dashboard.
- Project documentation and presentation preparation.

## 14. Conclusion

This project demonstrates how data engineering and analysis techniques can be applied to supermarket sales data to extract useful business insights.

By integrating data preprocessing, SQL analysis, visualization, and web development, the project provides an accessible way to explore sales performance and customer purchasing patterns.