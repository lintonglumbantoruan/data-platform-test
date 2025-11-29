import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5431,
    dbname="multipower",
    user="admin",
    password="admin"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS sales (
    sale_id INT,
    branch TEXT,
    customer TEXT,
    part_number TEXT,
    part_name TEXT,
    category TEXT,
    qty INT,
    unit_price NUMERIC,
    currency TEXT,
    sale_date DATE
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    branch TEXT,
    part_number TEXT,
    part_name TEXT,
    category TEXT,
    stock_on_hand INT,
    min_stock INT,
    uom TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS transfers (
    transfer_id INT,
    from_branch TEXT,
    to_branch TEXT,
    part_number TEXT,
    qty INT,
    transfer_date DATE
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS interchange (
    part_number TEXT,
    alt_part_number TEXT,
    notes TEXT
);
""")

conn.commit()
cur.close()
conn.close()

print("All CSV loaded successfully!")
