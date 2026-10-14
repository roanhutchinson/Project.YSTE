"""Draw a line chart of SPY's closing price and save it to Results/spy_prices.png."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_FOLDER / "Data" / "SPY.csv"
OUTPUT_FILE = PROJECT_FOLDER / "Results" / "spy_prices.png"

prices = pd.read_csv(DATA_FILE, parse_dates=["Date"])

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(prices["Date"], prices["Close"], color="#2a78d6", linewidth=1.5)

ax.set_title("SPY daily adjusted close, 2005–2024", loc="left")
ax.set_xlabel("Date")
ax.set_ylabel("Adjusted close (USD)")
ax.grid(axis="y", color="#e5e4e0", linewidth=0.8)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig(OUTPUT_FILE, dpi=200)
print(f"Saved {OUTPUT_FILE}")
