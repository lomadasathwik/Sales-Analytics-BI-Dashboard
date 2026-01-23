import sqlite3
import pandas as pd
import os

DB_PATH = "database/sales.db"

def create_database():
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_csv("data/sales_data.csv")
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()

def fetch_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM sales", conn)
    conn.close()
    return df
