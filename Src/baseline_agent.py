#Baseline agent: hold SPY when the 50-day average is above the 200-day average.
#python Src/baseline_agent.py

from pathlib import Path

import pandas as pd

SHORT_WINDOW = 50
LONG_WINDOW = 200


def moving_average(prices, days):
    """Average of the last `days` prices."""
    return sum(prices[-days:]) / days


def decide(past_prices):
    """Return 1 (hold SPY) or 0 (hold cash), using only the prices given."""
    prices = list(past_prices)
    if len(prices) < LONG_WINDOW:
        return 0
    if moving_average(prices, SHORT_WINDOW) > moving_average(prices, LONG_WINDOW):
        return 1
    return 0


if __name__ == "__main__":
    DATA_FILE = Path(__file__).resolve().parent.parent / "Data" / "SPY.csv"
    TEST_DATES = ["2010-07-17", "2008-10-15", "2009-03-09", "2009-08-03", "2020-03-23", "2012-06-11"]

    data = pd.read_csv(DATA_FILE, parse_dates=["Date"])

    print(f"{'Date':<12}{'MA50':>10}{'MA200':>10}{'Decision':>10}")
    for date in TEST_DATES:
        past = data[data["Date"] <= date]["Close"].tolist()
        ma50 = moving_average(past, SHORT_WINDOW)
        ma200 = moving_average(past, LONG_WINDOW)
        print(f"{date:<12}{ma50:>10.2f}{ma200:>10.2f}{decide(past):>10}")
