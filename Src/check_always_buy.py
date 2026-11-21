# Check: does always_buy in the backtest engine give the same result as buying and holding?
# python Src/check_always_buy.py

import pandas as pd

from backtest_engine import FEE, START_VALUE, load_prices, run_backtest
from simple_deciders import always_buy

TICKERS = ["SPY", "QQQ", "EFA"]
WINDOWS = [("2008-01-01", "2008-06-30"), ("2009-07-01", "2009-12-31")]


def window_prices(data, start, end):
    """Return three closing prices: first day, second day, and the day after the window ends."""
    in_window = data.index[(data["Date"] >= pd.Timestamp(start)) & (data["Date"] <= pd.Timestamp(end))]
    first, last = in_window[0], in_window[-1]
    return data.at[first, "Close"], data.at[first + 1, "Close"], data.at[last + 1, "Close"]


if __name__ == "__main__":
    print(f"{'Fund':<5}{'Window':<25}{'Engine':>12}{'Buy & hold':>12}{'Gap':>9}{'Switches':>10}  Matches fee?")

    for ticker in TICKERS:
        data = load_prices(ticker)
        for start, end in WINDOWS:
            result = run_backtest(data, always_buy, start, end)
            engine = result["Value"].iloc[-1]

            p_first, p_second, p_after = window_prices(data, start, end)
            buy_and_hold = START_VALUE * p_after / p_first
            # Same as buy and hold, except the fee is taken off on day 1:
            with_fee = START_VALUE * (p_second / p_first - FEE) * p_after / p_second

            switches = result["Switch"].sum()
            ok = abs(engine - with_fee) < 0.01 and switches == 1 and result["Switch"].iloc[0] == 1
            print(f"{ticker:<5}{start + ' to ' + end:<25}{engine:>12,.2f}{buy_and_hold:>12,.2f}"
                  f"{engine - buy_and_hold:>9.2f}{switches:>10}  {'yes' if ok else 'NO'}")
