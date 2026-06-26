import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("ecommerce.db")

cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# PRODUCTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    price INTEGER NOT NULL
)
""")

#  CART TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS cart(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    product_name TEXT NOT NULL,
    price INTEGER NOT NULL
)
""")

# ORDERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    total INTEGER NOT NULL
)
""")

#  SAMPLE PRODUCTS
cursor.execute("SELECT COUNT(*) FROM products")
count = cursor.fetchone()[0]

if count == 0:
    sample_products = [
        ("Laptop", 50000),
        ("Mouse", 700),
        ("Keyboard", 1500),
        ("Headphones", 2500),
        ("Monitor", 12000),
        ("Printer", 8000),
        ("USB Cable", 300),
        ("Webcam", 2200)
    ]

    cursor.executemany(
        "INSERT INTO products(product_name, price) VALUES (?, ?)",
        sample_products
    )

conn.commit()
conn.close()

print("ecommerce.db created successfully!")