DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    sale_date TEXT NOT NULL
);

INSERT INTO sales(product, category, quantity, price, sale_date)
VALUES
('Lenovo Laptop', 'Technology', 2, 2500.00, '2026-07-01'),
('Logitech Mouse', 'Accessories', 5, 80.00, '2026-07-01'),
('Redragon Keyboard', 'Accessories', 3, 150.00, '2026-07-02'),
('Samsung Monitor', 'Technology', 1, 900.00, '2026-07-02');
