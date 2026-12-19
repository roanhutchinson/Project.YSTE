# How much will the full AI run cost? Uses the REAL cost per call from the 3-window test run.
# python Src/estimate_cost.py   (no AI calls, €0)

import json
from math import ceil

from backtest_engine import DECIDE_EVERY, load_prices
from run_record import RECORDS_DIR
from run_baseline import TICKERS

BUDGET_EUR = 400  # PROTOCOL.md #16
REPEATS = 3       # PROTOCOL.md #15
TEAM_SIZE = 4
TEAM_EXTRA = 1.10  # guess: a team call costs about 10% more (it also reads the earlier votes and reasons)
SPARE = 1.10       # 10% extra for calls lost when a run stops halfway and is restarted


def all_windows():
    """Every window from 2006 to 2024, including the 2024 windows kept back for the very end."""
    return [(f"{y}-01-01", f"{y}-06-30") for y in range(2006, 2025)] + \
           [(f"{y}-07-01", f"{y}-12-31") for y in range(2006, 2025)]


def decisions_per_repeat():
    """How many decisions one decider makes across every window of every fund."""
    total = 0
    for ticker in TICKERS:
        dates = load_prices(ticker)["Date"]
        for start, end in all_windows():
            days = ((dates >= start) & (dates <= end)).sum()
            total += ceil(days / DECIDE_EVERY)  # a decision on day 1, then every 5 trading days
    return total


def cost_per_call():
    """Average real cost of one good call in the 3-window test run."""
    with open(RECORDS_DIR / "single_test.jsonl") as f:
        calls = [json.loads(line) for line in f]
    good = [c for c in calls if "cost_eur" in c and "error" not in c]
    return sum(c["cost_eur"] for c in good) / len(good), len(good)


def spent_so_far():
    total = 0.0
    for path in RECORDS_DIR.glob("*.jsonl"):
        with open(path) as f:
            total += sum(json.loads(line).get("cost_eur", 0) for line in f)
    return total


if __name__ == "__main__":
    per_call, calls_measured = cost_per_call()
    decisions = decisions_per_repeat()
    single = decisions * REPEATS * per_call * SPARE
    team = decisions * REPEATS * TEAM_SIZE * per_call * TEAM_EXTRA * SPARE
    spent = spent_so_far()

    print(f"Real cost per call (from {calls_measured} calls in the test run): €{per_call:.5f}")
    print(f"Decisions per decider, all {len(all_windows()) * len(TICKERS)} windows: {decisions:,}\n")
    print(f"Single agent, {REPEATS} repeats:          {decisions * REPEATS:>7,} calls   €{single:7.2f}")
    print(f"Team of {TEAM_SIZE}, {REPEATS} repeats:            {decisions * REPEATS * TEAM_SIZE:>7,} calls   €{team:7.2f}")
    print(f"Full run (with 10% spare):                       €{single + team:7.2f}")
    print(f"Already spent on tests:                          €{spent:7.2f}")
    print(f"Budget left after the full run:                  €{BUDGET_EUR - spent - single - team:7.2f}"
          f"  (budget €{BUDGET_EUR})")
    print(f"\nFor comparison, with 1 repeat instead of {REPEATS}:            €{(single + team) / REPEATS:7.2f}")
