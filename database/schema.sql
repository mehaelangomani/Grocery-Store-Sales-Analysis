CREATE TABLE IF NOT EXISTS sales (
    invoice_id TEXT PRIMARY KEY,
    branch TEXT NOT NULL,
    city TEXT NOT NULL,
    customer_type TEXT NOT NULL,
    gender TEXT NOT NULL,
    product_line TEXT NOT NULL,
    unit_price REAL NOT NULL,
    quantity INTEGER NOT NULL,
    tax_5_percent REAL NOT NULL,
    total REAL NOT NULL,
    sale_date TEXT NOT NULL,
    sale_time TEXT NOT NULL,
    payment TEXT NOT NULL,
    cogs REAL NOT NULL,
    gross_margin_percentage REAL NOT NULL,
    gross_income REAL NOT NULL,
    rating REAL NOT NULL
);
