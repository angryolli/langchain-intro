import sqlite3
import os
import sys

conn = sqlite3.connect("SalesDB/sales.db")

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS orders")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
id INTEGER PRIMARY KEY AUTOINCREMENT,
customer_name TEXT NOT NULL,
product_name TEXT NOT NULL,
quantity INTEGER NOT NULL,
price REAL NOT NULL,
total REAL NOT NULL
)
""")


cursor.execute("""
INSERT INTO orders (customer_name, product_name, quantity, price, total) VALUES
('John Doe', 'Laptop', 1, 1000.00, 1000.00),
('Jane Smith', 'Smartphone', 2, 500.00, 1000.00),
('Bob Johnson', 'Tablet', 3, 200.00, 600.00),
('Alice', 'Keyboard', 5, 200.00, 1000.00),
('Bob', 'Monitor', 6, 300.00, 1800.00),
('Charlie', 'Speaker', 7, 400.00, 2800.00),
('David', 'Printer', 8, 500.00, 4000.00),
('Eve', 'Scanner', 9, 600.00, 5400.00),
('Frank', 'Tablet', 10, 700.00, 7000.00),
('George', 'Webcam', 11, 800.00, 8800.00)
""")

conn.commit()
conn.close()
