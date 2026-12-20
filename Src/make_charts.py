# Chart for the report and poster: the average Sharpe ratio of each decider, with its 95% bootstrap range.
# python Src/make_charts.py    (run score_all.py first)   -> Results/sharpe_by_decider.png

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from save_results import RESULTS_DIR
from stats import BOOTSTRAP_ROUNDS, BOOTSTRAP_SEED

LABELS = {"buy_hold": "Buy and hold", "baseline": "Baseline rule (50/200)", "random": "Random (coin flip)",
          "single": "Single AI agent", "team": "Team of 4 AI agents"}
CONTROL, AI = "#257de0", "#f47230"  # blue for the simple rules, orange for the AIs


def mean_and_range(values):
    values = np.asarray(values)
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    averages = values[rng.integers(0, len(values), size=(BOOTSTRAP_ROUNDS, len(values)))].mean(axis=1)
    low, high = np.percentile(averages, [2.5, 97.5])
    return values.mean(), low, high


if __name__ == "__main__":
    scores = pd.read_csv(RESULTS_DIR / "scores.csv")
    names = [n for n in LABELS if n in set(scores["decider"])]

    fig, ax = plt.subplots(figsize=(10, 0.8 * len(names) + 1.6))
    for row, name in enumerate(reversed(names)):
        sharpes = scores.loc[scores["decider"] == name, "sharpe"]
        mean, low, high = mean_and_range(sharpes)
        colour = AI if name in ("single", "team") else CONTROL
        ax.plot([low, high], [row, row], color=colour, linewidth=2, solid_capstyle="round")
        ax.plot(mean, row, "o", color=colour, markersize=9, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(f"{mean:.2f}  ({len(sharpes)} windows)", (high, row), xytext=(8, 0),
                    textcoords="offset points", va="center", color="#333333")

    ax.set_yticks(range(len(names)), [LABELS[n] for n in reversed(names)])
    ax.axvline(0, color="#999999", linewidth=0.8, linestyle="--")
    ax.set_xlabel("Average Sharpe ratio per test window (higher is better). Line = 95% bootstrap range")
    ax.set_title("Which decider did best? (2006–2023)", loc="left")
    ax.plot([], [], "o-", color=CONTROL, label="Simple rules (controls)")
    ax.plot([], [], "o-", color=AI, label="AI agents")
    ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1, 1), ncol=2)  # above the chart, right
    ax.grid(axis="x", color="#e5e4e0", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.margins(x=0.25)

    fig.tight_layout()
    out = RESULTS_DIR / "sharpe_by_decider.png"
    fig.savefig(out, dpi=200)
    print(f"Saved {out}")
