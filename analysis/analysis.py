import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    port=5431,
    dbname="multipower",
    user="admin",
    password="admin"
)

# 1️⃣ TOP 10 FASTEST MOVING PARTS
print("\n=== TOP 10 FASTEST MOVING PARTS ===")
query1 = """
SELECT part_number, SUM(qty) AS total_sold
FROM sales
GROUP BY part_number
ORDER BY total_sold DESC
LIMIT 10;
"""
df1 = pd.read_sql(query1, conn)
print(df1)


# 2️⃣ RESTOCKING NEEDS (branch dengan stok < min_stock)
print("\n=== RESTOCKING NEEDS ===")
query2 = """
SELECT branch, part_number, part_name, stock_on_hand, min_stock
FROM inventory
WHERE stock_on_hand < min_stock;
"""
df2 = pd.read_sql(query2, conn)
print(df2)


# 3️⃣ LOST SALES (versi sederhana)
# kondisi: ada sales, tapi stok part tersebut = 0
print("\n=== LOST SALES (simple version) ===")
query3 = """
SELECT s.sale_id, s.branch, s.part_number, s.qty, i.stock_on_hand
FROM sales s
JOIN inventory i 
    ON s.part_number = i.part_number 
    AND s.branch = i.branch
WHERE i.stock_on_hand = 0;
"""
df3 = pd.read_sql(query3, conn)
print(df3)


# 4️⃣ SUPPLY CHAIN OPTIMIZATION
# part paling laku, lalu branch yang punya stok terbanyak
print("\n=== SUPPLY OPTIMIZATION (Excess Stock Branch) ===")

# Step A – ambil MOST DEMANDED PART
query_top_part = """
SELECT part_number, SUM(qty) AS total_sold
FROM sales
GROUP BY part_number
ORDER BY total_sold DESC
LIMIT 1;
"""

top_part_df = pd.read_sql(query_top_part, conn)
top_part = top_part_df.iloc[0]["part_number"]

print("Most demanded part:", top_part)

# Step B – cari branch yang punya stok terbanyak untuk part ini
query_excess = f"""
SELECT branch, stock_on_hand
FROM inventory
WHERE part_number = '{top_part}'
ORDER BY stock_on_hand DESC
LIMIT 1;
"""

df4 = pd.read_sql(query_excess, conn)
print("\nBranch with highest excess stock:")
print(df4)


conn.close()
