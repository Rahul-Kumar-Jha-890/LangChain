import sqlite3
import os

db_path = r"D:\Projects\LangChain\CH-3\SalesDB\Sales.db"

conn = sqlite3.connect(db_path)
print("Connected successfully!")

cursor = conn.cursor()

cursor.execute("""
create TABLE IF NOT EXISTS orders(
id INTEGER PRIMARY KEY,
customer_name TEXT NOT NULL,
product_name TEXT NOT NULL,
quantity INTEGER NOT NULL,
price REAL NOT NULL,
total REAL NOT NULL)"""
)

# Check existing records
cursor.execute("SELECT COUNT(*) FROM orders")

count = cursor.fetchone()[0]

# Insert only if table is empty
if count == 0:
    cursor.execute("""
    INSERT INTO orders(customer_name, product_name, quantity, price, total)
    VALUES
    ("RJ", "LAPTOP", 1, 50000, 50000),
    ("John Doe", "MOBILE", 5, 20000, 100000),
    ("Jane Smith", "TABLET", 3, 15000, 45000)
    """)

    print("Records inserted successfully!")

else:
    print(f"Table already contains {count} records.")

#cursor.execute("DELETE FROM orders")
#cursor.execute("DELETE FROM sqlite_sequence WHERE name='orders'")
conn.commit()
conn.close()