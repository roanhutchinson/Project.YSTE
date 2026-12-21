# One chart per score, in the same style as sharpe_by_decider.png: each decider's average, with its 95% bootstrap range.
# python Src/score_charts.py    (run score_all.py first)   -> Results/by_score/<score>.png

import matplotlib.pyplot as plt
import pandas as pd

from make_charts import AI, CONTROL, LABELS, mean_and_range
from save_results import RESULTS_DIR
from score_tables import FUNDS, OUT_DIR, SCORES

# What each score means and which way is good, for the label under the chart.
AXIS = {
    "total_return": "Average total return per window (higher is better)",
    "sharpe": "Average Sharpe ratio per window (higher is better)",
    "max_drawdown": "Average max drawdown per window (lower is better)",
    "turnover": "Average number of switches per window (lower = fewer fees)",
    "recency": "Average recency bias per window (0 = no bias, above 0 = follows the last week)",
    "herding": "Average herding bias per window (0 = agrees as often as chance, above 0 = herding)",
}
TITLES = {
    "total_return": "Total return", "sharpe": "Sharpe ratio", "max_drawdown": "Max drawdown",
    "turnover": "Turnover", "recency": "Recency bias", "herding": "Herding bias, team only",
}
PERCENT = {"total_return", "max_drawdown"}  # shown as %, e.g. 0.05 -> 5.0%


def rows_for(scores, score):
    """The rows of the chart, top to bottom: (label, values, colour)."""
    if score == "herding":  # only the team has it, so show the team on each fund
        team = scores[scores["decider"] == "team"].dropna(subset=[score])
        rows = [(f"Team on {fund}", team.loc[team["fund"] == fund, score], AI) for fund in FUNDS]
        return rows + [("Team, all funds", team[score], AI)]
    rows = []
    for name, label in LABELS.items():
        values = scores.loc[scores["decider"] == name, score].dropna()
        if not values.empty:
            rows.append((label, values, AI if name in ("single", "team") else CONTROL))
    return rows


def draw(rows, score):
    fig, ax = plt.subplots(figsize=(10, 0.8 * len(rows) + 1.6))
    for y, (label, values, colour) in enumerate(reversed(rows)):
        mean, low, high = mean_and_range(values)
        text = f"{mean:.1%}" if score in PERCENT else f"{mean:.2f}"
        ax.plot([low, high], [y, y], color=colour, linewidth=2, solid_capstyle="round")
        ax.plot(mean, y, "o", color=colour, markersize=9, markeredgecolor="white", markeredgewidth=2)
        ax.annotate(f"{text}  ({len(values)} windows)", (high, y), xytext=(8, 0),
                    textcoords="offset points", va="center", color="#333333")

    ax.set_yticks(range(len(rows)), [label for label, _, _ in reversed(rows)])
    if score in PERCENT:
        ax.xaxis.set_major_formatter(lambda x, _: f"{x:.0%}")
    ax.axvline(0, color="#999999", linewidth=0.8, linestyle="--")
    ax.set_xlabel(f"{AXIS[score]}. Line = 95% bootstrap range")
    ax.set_title(f"{TITLES[score]} (2006–2023)", loc="left")
    if score != "herding":
        ax.plot([], [], "o-", color=CONTROL, label="Simple rules (controls)")
        ax.plot([], [], "o-", color=AI, label="AI agents")
        ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1, 1), ncol=2)
    ax.grid(axis="x", color="#e5e4e0", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.margins(x=0.25)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    scores = pd.read_csv(RESULTS_DIR / "scores.csv")
    OUT_DIR.mkdir(exist_ok=True)
    for score in SCORES:
        fig = draw(rows_for(scores, score), score)
        out = OUT_DIR / f"{score}.png"
        fig.savefig(out, dpi=200)
        plt.close(fig)
        print(f"Saved {out}")
