"""Download daily SPY closing prices and save them to Data/SPY.csv."""

from pathlib import Path

import yfinance as yf

TICKER = "SPY"
START = "2005-01-01"
END = "2025-01-01"  # yfinance does not include the end date

DATA_FOLDER = Path(__file__).resolve().parent.parent / "Data"
OUTPUT_FILE = DATA_FOLDER / f"{TICKER}.csv"

# auto_adjust=True means Close is adjusted for dividends and splits
prices = yf.download(TICKER, start=START, end=END, auto_adjust=True,
                     progress=False, multi_level_index=False)

if prices.empty:
    raise SystemExit("Download failed: no data came back. Check your internet connection.")

prices = prices[["Close"]].reset_index()
prices.to_csv(OUTPUT_FILE, index=False)

print(f"Saved {OUTPUT_FILE}")
print(f"Number of rows: {len(prices)}")
print("\nFirst 3 rows:")
print(prices.head(3).to_string(index=False))
print("\nLast 3 rows:")
print(prices.tail(3).to_string(index=False))
