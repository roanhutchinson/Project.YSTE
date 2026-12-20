# Score every decider on every test window, and save the table to Results/scores.csv.
# python Src/score_all.py           (the 108 test windows)
# python Src/score_all.py --final   (the 2024 windows, saved to Results/scores_2024.csv)
# The formulas are in docs/METRICS.md. A decider with no saved results yet is skipped.

import sys

import pandas as pd

from backtest_engine import DECIDE_EVERY, START_VALUE, load_prices, run_backtest
from metrics import herding, max_drawdown, recency, sharpe
from run_baseline import TICKERS, test_windows
from run_full import FINAL_WINDOWS
from save_results import RESULTS_DIR
from simple_deciders import always_buy

try:
    from metrics import turnover  # Roan writes this
except ImportError:
    turnover = None

DECIDERS = {  # name in the table: folder in Results/ (buy and hold is worked out here, not saved)
    "buy_hold": None,
    "baseline": "baseline",
    "random": "random_seed42",
    "single": "single_r1",
    "team": "team_r1",
}


def price_changes(data, dates, days):
    """For each decision date: the price that day minus the price `days` trading days before."""
    prices = data["Close"].tolist()
    index = {date: i for i, date in enumerate(data["Date"])}
    return [prices[index[d]] - prices[index[d] - days] for d in dates]


def score(result, data, team_votes=None):
    decisions = result.iloc[::DECIDE_EVERY]
    votes = decisions["Position"].tolist()
    dates = decisions["Date"].tolist()
    row = {
        "total_return": result["Value"].iloc[-1] / START_VALUE - 1,
        "sharpe": sharpe(result["Return"]),
        "max_drawdown": max_drawdown(result["Value"]),
        "turnover": turnover(result["Position"].tolist()) if turnover else None,
        "recency": recency(votes, price_changes(data, dates, 5), price_changes(data, dates, 60)),
        "herding": herding(team_votes) if team_votes is not None else None,
    }
    return row


def load_result(folder, ticker, start):
    path = RESULTS_DIR / folder / f"{folder}_{ticker}_{start}.csv"
    return pd.read_csv(path, parse_dates=["Date"]) if path.exists() else None


def load_team_votes(folder, ticker, start):
    path = RESULTS_DIR / folder / "votes" / f"votes_{ticker}_{start}.csv"
    if not path.exists():
        return None
    return pd.read_csv(path).drop(columns="Date").astype(int).values.tolist()


if __name__ == "__main__":
    final = "--final" in sys.argv
    windows = FINAL_WINDOWS if final else [(t, s, e) for t in TICKERS for s, e in test_windows()]
    data = {t: load_prices(t) for t in TICKERS}

    rows = []
    for name, folder in DECIDERS.items():
        missing = 0
        for ticker, start, end in windows:
            if folder is None:
                result = run_backtest(data[ticker], always_buy, start, end)
            else:
                result = load_result(folder, ticker, start)
            if result is None:
                missing += 1
                continue
            votes = load_team_votes(folder, ticker, start) if name == "team" else None
            rows.append({"decider": name, "fund": ticker, "start": start, **score(result, data[ticker], votes)})
        if missing:
            print(f"{name}: {missing} of {len(windows)} windows not run yet (skipped)")

    table = pd.DataFrame(rows)
    out = RESULTS_DIR / ("scores_2024.csv" if final else "scores.csv")
    table.to_csv(out, index=False)
    if turnover is None:
        print("turnover() isn't written yet, so the turnover column is empty.")

    print("\nAverage of each score, per decider:")
    summary = table.drop(columns=["fund", "start"]).groupby("decider", sort=False).mean(numeric_only=True)
    summary.insert(0, "windows", table.groupby("decider", sort=False).size())
    print(summary.round(3).to_string())
    print(f"\nSaved {out}")
