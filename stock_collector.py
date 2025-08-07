import yfinance as yf
import yaml
from datetime import datetime
from db_utils import connect_db, create_table, insert_data

def fetch_prices(tickers):
    data = []
    for ticker in tickers:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1d", interval="1m")
        if not hist.empty:
            latest = hist.iloc[-1]
            data.append({
                "ticker": ticker,
                "price": latest["Close"],
                "volume": latest["Volume"],
                "timestamp": datetime.now()
            })
    return data

def run():
    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    conn = connect_db()
    create_table(conn)

    prices = fetch_prices(config["tickers"])
    if prices:
        insert_data(conn, prices)
        print("✅ Data inserted.")
    else:
        print("⚠️ No data returned.")
    conn.close()

if __name__ == "__main__":
    run()
