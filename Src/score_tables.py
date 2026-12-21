# One small table per score: the average of each decider, its 95% bootstrap range, and the average per fund.
# python Src/score_tables.py    (run score_all.py first)   -> Results/by_score/<score>.csv

import pandas as pd

from make_charts import LABELS, mean_and_range
from save_results import RESULTS_DIR

SCORES = ["total_return", "sharpe", "max_drawdown", "turnover", "recency", "herding"]
FUNDS = ["SPY", "QQQ", "EFA"]
OUT_DIR = RESULTS_DIR / "by_score"


def score_table(scores, score):
    """One row per decider that has this score (herding: only the team)."""
    rows = []
    for name in LABELS:
        values = scores.loc[scores["decider"] == name, ["fund", score]].dropna()
        if values.empty:
            continue  # e.g. buy and hold has no herding score
        mean, low, high = mean_and_range(values[score])
        row = {"decider": name, "windows": len(values), "average": mean,
               "95% range low": low, "95% range high": high}
        for fund in FUNDS:
            row[f"average {fund}"] = values.loc[values["fund"] == fund, score].mean()
        rows.append(row)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    scores = pd.read_csv(RESULTS_DIR / "scores.csv")
    OUT_DIR.mkdir(exist_ok=True)
    for score in SCORES:
        table = score_table(scores, score)
        table.to_csv(OUT_DIR / f"{score}.csv", index=False)
        print(f"\n{score}:")
        print(table.round(3).to_string(index=False))
    print(f"\nSaved {len(SCORES)} tables in {OUT_DIR}")
