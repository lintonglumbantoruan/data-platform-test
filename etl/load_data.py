import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    port=5431,
    dbname="multipower",
    user="admin",
    password="admin"
)

cur = conn.cursor()

files = {
    "sales": "../csv/sales.csv",
    "inventory": "../csv/inventory.csv",
    "transfers": "../csv/transfers.csv",
    "interchange": "../csv/interchange.csv"
}

for table, file in files.items():
    df = pd.read_csv(file)

    for _, row in df.iterrows():
        cols = ",".join(df.columns)
        placeholders = ",".join(["%s"] * len(row))
        query = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"
        cur.execute(query, tuple(row))

conn.commit()
cur.close()
conn.close()

print("All CSV loaded successfully!")
