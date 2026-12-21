# Run the random decider on every test window (same windows as the baseline) and save each one.
# python Src/run_random.py
# python Src/run_random.py --final   the 2024 windows, ONCE, at the very end (PROTOCOL.md #3)

import random
import sys

from backtest_engine import load_prices, run_backtest
from random_decider import baseline_switch_chance, make_random_decider
from run_baseline import TICKERS, final_windows, test_windows
from save_results import save_results

SEED = 42  # change this to get a different (but repeatable) set of coin flips


if __name__ == "__main__":
    windows = final_windows() if "--final" in sys.argv else test_windows()
    rng = random.Random(SEED)
    switch_chance = baseline_switch_chance()
    print(f"Seed: {SEED}   Switch chance per decision: {switch_chance:.4f} (copied from the baseline)\n")

    print(f"{'Fund':<6}{'Windows':>8}{'Average final value':>22}{'Switches':>10}")
    for ticker in TICKERS:
        data = load_prices(ticker)
        final_values = []
        switches = 0
        for start, end in windows:
            decider = make_random_decider(rng, switch_chance)  # fresh decider for every window
            result = run_backtest(data, decider, start, end)
            save_results(result, f"random_seed{SEED}", ticker, start)
            final_values.append(result["Value"].iloc[-1])
            switches += result["Switch"].sum()
        average = sum(final_values) / len(final_values)
        print(f"{ticker:<6}{len(final_values):>8}{average:>22,.2f}{switches:>10}")
