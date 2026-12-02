# The 2005 effort test (PROTOCOL.md #17): which effort level should the AI use?
# Runs low, medium and high, 3 times each, on 5 decision days in 2005. 2005 is not a test window.
# It shows only cost, valid replies and agreement. Never profit, because choosing on profit would be tuning.
# python Src/effort_test.py      (costs real money: roughly €0.30 to €1.50)

from pathlib import Path

from ask_agent import ask_agent
from backtest_engine import load_prices
from lookahead_alarm import PastPrices
from run_record import RECORDS_DIR
import json

PROJECT = Path(__file__).resolve().parent.parent
INSTRUCTIONS = PROJECT / "locked" / "single_agent.md"
RUN_NAME = "effort_test"
LEVELS = ["low", "medium", "high"]
REPEATS = 3
DAYS = ["2005-07-01", "2005-08-01", "2005-09-01", "2005-10-03", "2005-11-01"]  # one per month, Jul to Nov


def run():
    if (RECORDS_DIR / f"{RUN_NAME}.jsonl").exists():
        raise SystemExit(f"STOP: Results/run_records/{RUN_NAME}.jsonl already exists. The test only runs once.")

    data = load_prices("SPY")
    prices = data["Close"].tolist()
    for level in LEVELS:
        for date in DAYS:
            day = data.index[data["Date"] >= date][0]  # first trading day on or after the date
            for repeat in range(1, REPEATS + 1):
                vote, reason = ask_agent(INSTRUCTIONS, PastPrices(prices[: day + 1]), position=0,
                                         run_name=RUN_NAME, effort=level)
                print(f"{level:<7}{data.at[day, 'Date'].date()}  repeat {repeat}:  vote {vote}  {reason}")


def summary():
    with open(RECORDS_DIR / f"{RUN_NAME}.jsonl") as f:
        records = [json.loads(line) for line in f]

    print(f"\n{'Effort':<8}{'Calls':>6}{'Valid':>7}{'Cost per call':>15}{'Output tokens':>15}{'Days all 3 agree':>18}")
    for level in LEVELS:
        mine = [r for r in records if r["effort"] == level]
        valid = [r for r in mine if r.get("vote") in (0, 1)]
        cost = sum(r.get("cost_eur", 0) for r in mine) / len(mine) if mine else 0
        out = sum(r.get("output_tokens", 0) for r in mine) / len(mine) if mine else 0
        votes_by_day = {}
        for r in valid:
            votes_by_day.setdefault(r["message"], []).append(r["vote"])
        agree = sum(1 for v in votes_by_day.values() if len(v) == REPEATS and len(set(v)) == 1)
        print(f"{level:<8}{len(mine):>6}{len(valid):>7}{'€' + format(cost, '.4f'):>15}{out:>15.0f}"
              f"{str(agree) + ' of ' + str(len(DAYS)):>18}")
    total = sum(r.get("cost_eur", 0) for r in records)
    print(f"\nTotal cost of the test: €{total:.2f}")


if __name__ == "__main__":
    try:
        run()
    finally:
        if (RECORDS_DIR / f"{RUN_NAME}.jsonl").exists():
            summary()
