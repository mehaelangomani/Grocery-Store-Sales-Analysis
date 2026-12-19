# GROCERY STORE SALES ANALYSIS
## DATA PREPROCESSING REPORT

---

## 1. Project Overview

This report documents the inspection, cleaning, and validation of the Grocery Store Sales dataset.

The main objective of data preprocessing is to improve data quality, maintain consistency, and prepare the dataset for further analysis.

## 2. Dataset Information

- **Dataset Name:** Supermarket Sales
- **Original Source:** Kaggle
- **Original Uploader:** Aung Pyae
- **Download Source:** GitHub mirror
- **GitHub Repository:** https://github.com/deepakorani/Supermarket-Sales-Kaggle-Dataset
- **File Format:** CSV
- **Original Records:** 1,000
- **Total Columns:** 17
- **Usage:** Used for academic project analysis. Redistribution permissions have not been confirmed.

## 3. Dataset Inspection

The original dataset was inspected using Python and the Pandas library to understand its structure and identify possible data quality issues.

The inspection produced the following results:

- Total records: 1,000
- Total columns: 17
- Missing values: 0
- Duplicate rows: 0
- Invalid dates: 0
- Invalid times: 0
- Numerical columns: 8
- Text columns: 9

The dataset contains information about invoices, branches, cities, customer types, genders, product lines, unit prices, quantities, payment methods, sales totals, gross income, and customer ratings.

## 4. Data Cleaning Operations

The dataset was cleaned using Python and Pandas.

The following operations were performed:

1. Loaded the original CSV dataset.
2. Removed unnecessary leading and trailing spaces from text columns.
3. Converted the Date column into datetime format.
4. Standardized the Time column into HH:MM:SS format.
5. Checked for invalid date and time values.
6. Checked for duplicate rows and removed them if present.
7. Saved the cleaned dataset separately as `cleaned_sales.csv`.

The original dataset was preserved without overwriting it.

## 5. Missing Values and Duplicate Handling

The dataset was checked for missing values and duplicate records.

**Missing Values:**
- No missing values were found in any of the 17 columns.
- Therefore, no missing-value imputation was required.

**Duplicate Records:**
- Duplicate rows detected: 0
- Duplicate rows removed: 0

Since the dataset contained no missing values or duplicate records, no additional treatment was necessary.

## 6. Date and Time Formatting

The original Date and Time columns were stored as text values.

The following transformations were performed:

- The Date column was standardized into YYYY-MM-DD format.
- The Time column was standardized into HH:MM:SS format.
- Both columns were checked for invalid values.

**Validation Results:**
- Invalid dates: 0
- Invalid times: 0
- Earliest date: 2019-01-01
- Latest date: 2019-03-30

All date and time values were successfully converted and validated.

## 7. Outlier Detection and Treatment

Potential outliers were identified using the Interquartile Range (IQR) method.

The IQR method identifies values outside the following limits:

- Lower Limit = Q1 - 1.5 × IQR
- Upper Limit = Q3 + 1.5 × IQR

**Outlier Detection Results:**

- Unit price: 0 potential outliers
- Quantity: 0 potential outliers
- Tax 5%: 9 potential outliers
- Total: 9 potential outliers
- cogs: 9 potential outliers
- gross margin percentage: 0 potential outliers
- gross income: 9 potential outliers
- Rating: 0 potential outliers

Nine potential high-value transactions were identified in the monetary columns.

These transactions appeared plausible and were not identified as obvious data-entry errors. Therefore, they were retained in the cleaned dataset rather than removed.

## 8. Categorical Data Handling and Encoding

The categorical columns were inspected to identify their unique values and check for inconsistent labels.

The dataset contains the following categories:

- Branches: A, B, C
- Cities: Yangon, Naypyitaw, Mandalay
- Customer types: Member, Normal
- Genders: Male, Female
- Product lines: Six categories
- Payment methods: Cash, Credit card, Ewallet

No inconsistent category labels were observed during inspection.

Categorical encoding was not applied because the preprocessing stage focused on preparing the dataset for analysis rather than training a machine learning model.

The original category labels were preserved for readability.

## 9. Final Dataset Details and Validation

After cleaning, the dataset was saved as `data/cleaned_sales.csv`.

**Final Dataset Summary:**

- Original records: 1,000
- Final records: 1,000
- Original columns: 17
- Final columns: 17
- Missing values: 0
- Duplicate rows: 0


### Original Dataset Data Types

The original dataset contains 17 columns with the following data types:

**Text columns (9):**
- Invoice ID
- Branch
- City
- Customer type
- Gender
- Product line
- Date
- Time
- Payment

**Numerical columns (8):**
- Unit price – float64
- Quantity – int64
- Tax 5% – float64
- Total – float64
- cogs – float64
- gross margin percentage – float64
- gross income – float64
- Rating – float64


The cleaned CSV was loaded again using Pandas to verify that it was saved correctly.

The validation confirmed that all 1,000 records and 17 columns were present. The Date column was successfully parsed into datetime format, and the Time column contained standardized HH:MM:SS values.

## 10. Conclusion

The Supermarket Sales dataset was successfully inspected, cleaned, and validated using Python and Pandas.

The preprocessing process included text cleaning, date and time standardization, missing-value checks, duplicate checks, and outlier detection.

The final cleaned dataset contains 1,000 records and 17 columns. Potential outliers were retained after inspection because they were not identified as obvious errors.

The cleaned dataset is ready to be handed over for further exploratory data analysis and visualization.

## 11. Project Files

The following files were created as part of the preprocessing work:

- `data/raw_sales.csv` – Original dataset.
- `data/cleaned_sales.csv` – Cleaned dataset.
- `preprocessing/inspect_data.py` – Dataset inspection and validation script.
- `preprocessing/clean_data.py` – Data cleaning script.
- `preprocessing/preprocessing_report.md` – Preprocessing documentation.
