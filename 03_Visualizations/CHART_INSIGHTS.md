# Grocery Store Sales Analysis — Visualization Insights

## Dataset validation
- Records: **1,000**
- Columns: **17**
- Required fields for the four charts are present.
- The chart values were calculated directly from the supplied CSV.

## Key findings
1. **Branch sales:** Branch C has the highest sales: **110,568.71**.
2. **Product line sales:** Food and beverages is the highest-selling product line: **56,144.84**.
3. **Payment methods:** Ewallet is the most frequently used payment method, with **345 transactions**.
4. **Gross income by city:** Naypyitaw has the highest gross income: **5,265.18**.

## Chart files
- `sales_by_branch.png`
- `sales_by_product_line.png`
- `transactions_by_payment.png`
- `gross_income_by_city.png`

## Reproduction
Install dependencies:
```bash
pip install pandas matplotlib
```
Run from the repository root:
```bash
python visualizations/create_charts.py
```
