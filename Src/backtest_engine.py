# Backtest engine: replays the past day by day and lets a decider pretend to trade.

from pathlib import Path

import pandas as pd

from lookahead_alarm import PastPrices, check_no_future

FEE = 0.001           # 0.1% of the money, paid every time the position switches
DECIDE_EVERY = 5      # trading days between decisions (about once a week)
START_VALUE = 10_000  # dollars at the start of every window


def load_prices(ticker="SPY"):
    """Read Data/<ticker>.csv and return the whole price table, sorted by date."""
    data_file = Path(__file__).resolve().parent.parent / "Data" / f"{ticker}.csv"
    data = pd.read_csv(data_file, parse_dates=["Date"])
    return data.sort_values("Date").reset_index(drop=True)


def run_backtest(data, decider, start, end):
    """Replay the window from `start` to `end`. Return a table with one row per day.

    `data` is the whole price table (Date, Close), from 2005 onwards.
    `decider` is a function like decide(past_prices). It returns 1 (own) or 0 (cash).
    The decider is only ever given prices up to and including the decision day.
    """
    all_prices = data["Close"].tolist()
    in_window = (data["Date"] >= pd.Timestamp(start)) & (data["Date"] <= pd.Timestamp(end))
    window_rows = data.index[in_window].tolist()

    rows = []
    position = 0  # every window starts in cash
    previous = 0
    value = START_VALUE

    for day_number, i in enumerate(window_rows):
        if day_number % DECIDE_EVERY == 0:
            past_prices = PastPrices(all_prices[: i + 1])  # every price up to and including today
            check_no_future(past_prices, all_prices, i)    # the alarm stops the run if this is ever wrong
            position = decider(past_prices)

        switch = 1 if position != previous else 0

        if i + 1 < len(all_prices):
            change = all_prices[i + 1] / all_prices[i] - 1  # the NEXT day's change
        else:
            change = 0.0  # no next day in the file (only on the very last day of the data)

        daily_return = position * change - FEE * switch
        value = value * (1 + daily_return)

        rows.append({
            "Date": data.at[i, "Date"],
            "Price": all_prices[i],
            "Position": position,
            "Switch": switch,
            "Return": daily_return,
            "Value": value,
        })
        previous = position

    return pd.DataFrame(rows)


if __name__ == "__main__":
    from baseline_agent import decide

    data = load_prices("SPY")

    for start, end in [("2008-01-01", "2008-06-30"), ("2009-07-01", "2009-12-31")]:
        result = run_backtest(data, decide, start, end)
        print(f"Baseline rule, {start} to {end}")
        print(f"  Days: {len(result)}   Days in the fund: {result['Position'].sum()}"
              f"   Switches: {result['Switch'].sum()}")
        print(f"  Final value: ${result['Value'].iloc[-1]:,.2f}")
