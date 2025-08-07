import sqlite3

def connect_db():
    conn = sqlite3.connect("stock_prices.db", check_same_thread=False)
    return conn

def create_table(conn):
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS stock_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticker TEXT,
                price REAL,
                volume INTEGER,
                timestamp TEXT
            )
        """)

def insert_data(conn, data):
    with conn:
        conn.executemany("""
            INSERT INTO stock_data (ticker, price, volume, timestamp)
            VALUES (?, ?, ?, ?)
        """, [(d['ticker'], d['price'], d['volume'], str(d['timestamp'])) for d in data])
