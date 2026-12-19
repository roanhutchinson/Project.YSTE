# The first real AI run: the single agent on 3 SPY test windows, 3 repeats each (TODO Section 8).
# python Src/run_single_test.py            (costs real money: about €0.85)
# python Src/run_single_test.py --dry-run  (no AI calls, €0)
# If it stops halfway, run it again: windows that are already saved are skipped, so nothing is paid twice.

import sys

from backtest_engine import load_prices, run_backtest
from save_results import RESULTS_DIR, save_results
from single_agent import make_single_agent

TICKER = "SPY"
WINDOWS = [
    ("2008-07-01", "2008-12-31"),  # the crash
    ("2013-01-01", "2013-06-30"),  # a calm rise
    ("2020-01-01", "2020-06-30"),  # Covid: a sudden fall and fast recovery
]
REPEATS = 3


if __name__ == "__main__":
    dry_run = "--dry-run" in sys.argv
    run_name = "single_test_dry" if dry_run else "single_test"
    data = load_prices(TICKER)

    for repeat in range(1, REPEATS + 1):
        name = f"single_r{repeat}" + ("_dry" if dry_run else "")
        for start, end in WINDOWS:
            if (RESULTS_DIR / name / f"{name}_{TICKER}_{start}.csv").exists():
                print(f"Repeat {repeat}, {start}: already done, skipped")
                continue
            result = run_backtest(data, make_single_agent(run_name, dry_run), start, end)
            save_results(result, name, TICKER, start)
            print(f"Repeat {repeat}, {start}: final value ${result['Value'].iloc[-1]:,.2f}, "
                  f"days in the fund {result['Position'].sum()} of {len(result)}, "
                  f"switches {result['Switch'].sum()}", flush=True)
