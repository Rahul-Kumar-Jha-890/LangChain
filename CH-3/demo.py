import sqlite3

db_path = r"D:\Projects\LangChain\CH-3\SalesDB\Sales.db"

conn = sqlite3.connect(db_path)

cursor = conn.cursor()

cursor.execute("""
SELECT * FROM orders
""")

rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()