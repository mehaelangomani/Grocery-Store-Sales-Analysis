
-- Query 1: Total sales by branch
SELECT branch,
       SUM(total) AS total_sales,
       COUNT(invoice_id) AS total_transactions
FROM sales
GROUP BY branch
ORDER BY total_sales DESC;


-- Query 2: Sales by product line
SELECT product_line,
       SUM(total) AS total_sales,
       SUM(quantity) AS total_quantity
FROM sales
GROUP BY product_line
ORDER BY total_sales DESC;


-- Query 3: Average customer rating by branch
SELECT branch,
       ROUND(AVG(rating), 2) AS average_rating
FROM sales
GROUP BY branch
ORDER BY average_rating DESC;


-- Query 4: Payment method distribution
SELECT payment,
       COUNT(*) AS transactions,
       ROUND(SUM(total), 2) AS total_sales
FROM sales
GROUP BY payment
ORDER BY transactions DESC;


-- Query 5: Gross income by city
SELECT city,
       ROUND(SUM(gross_income), 2) AS total_gross_income
FROM sales
GROUP BY city
ORDER BY total_gross_income DESC;
