# Run the baseline rule on every test window (SPY, QQQ, EFA, 2006 to 2023) and save each one.
# python Src/run_baseline.py
# python Src/run_baseline.py --final   the 2024 windows, ONCE, at the very end (PROTOCOL.md #3)

import sys

from backtest_engine import load_prices, run_backtest
from baseline_agent import decide
from save_results import save_results

TICKERS = ["SPY", "QQQ", "EFA"]
FIRST_YEAR = 2006
LAST_YEAR = 2023  # the 2024 windows are kept back until the very end (PROTOCOL.md decision 3)


def test_windows():
    """Return every half-year window from FIRST_YEAR to LAST_YEAR as (start, end) pairs."""
    windows = []
    for year in range(FIRST_YEAR, LAST_YEAR + 1):
        windows.append((f"{year}-01-01", f"{year}-06-30"))
        windows.append((f"{year}-07-01", f"{year}-12-31"))
    return windows


def final_windows():
    """The 2 kept-back 2024 windows (PROTOCOL.md decision 3)."""
    return [("2024-01-01", "2024-06-30"), ("2024-07-01", "2024-12-31")]


if __name__ == "__main__":
    final = "--final" in sys.argv
    windows = final_windows() if final else test_windows()
    if not final and any(start.startswith("2024") for start, _ in windows):
        raise SystemExit("STOP: the 2024 windows are kept back. They only run at the very end.")

    print(f"{'Fund':<6}{'Windows':>8}{'Average final value':>22}{'Files saved to':>18}")
    for ticker in TICKERS:
        data = load_prices(ticker)
        final_values = []
        for start, end in windows:
            result = run_backtest(data, decide, start, end)
            save_results(result, "baseline", ticker, start)
            final_values.append(result["Value"].iloc[-1])
        average = sum(final_values) / len(final_values)
        print(f"{ticker:<6}{len(final_values):>8}{average:>22,.2f}{'Results/baseline/':>18}")
