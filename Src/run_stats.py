# The statistics (PROTOCOL.md "main comparisons"): compare two deciders window by window on the Sharpe ratio.
# python Src/run_stats.py    (run score_all.py first)   -> Results/stats.csv

import pandas as pd

from save_results import RESULTS_DIR
from stats import bootstrap_range, wilcoxon_test

MAIN = [("single", "baseline"), ("team", "baseline"), ("team", "single")]  # PROTOCOL.md: the 3 main comparisons
EXTRA = [("single", "buy_hold"), ("team", "buy_hold"), ("single", "random"), ("team", "random"),
         ("baseline", "buy_hold"), ("baseline", "random")]
SCORE = "sharpe"  # PROTOCOL.md #7: the Sharpe ratio decides who did best


def compare(table, a, b):
    """A vs B on the windows where both have a score."""
    both = table[[a, b]].dropna()
    diff = both[a] - both[b]
    try:
        p = wilcoxon_test(both[a], both[b])
    except ValueError:  # every window exactly equal
        p = 1.0
    low, high = bootstrap_range(both[a], both[b])
    return {
        "A": a, "B": b, "windows": len(both),
        "average A": both[a].mean(), "average B": both[b].mean(), "average A - B": diff.mean(),
        "windows A won": int((diff > 0).sum()),
        "p (Wilcoxon)": p, "95% range low": low, "95% range high": high,
        "real? (p < 0.05)": "yes" if p < 0.05 else "no, could be luck",
    }


if __name__ == "__main__":
    scores = pd.read_csv(RESULTS_DIR / "scores.csv")
    table = scores.pivot_table(index=["fund", "start"], columns="decider", values=SCORE)

    rows = []
    for group, pairs in (("main", MAIN), ("extra", EXTRA)):
        for a, b in pairs:
            if a in table and b in table and len(table[[a, b]].dropna()) >= 2:
                rows.append({"group": group, **compare(table, a, b)})
            else:
                print(f"{a} vs {b}: not enough results yet (skipped)")

    out = pd.DataFrame(rows)
    out.to_csv(RESULTS_DIR / "stats.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_columns", 20):
        print(out.round(4).to_string(index=False))
    print(f"\nSaved {RESULTS_DIR / 'stats.csv'}")
