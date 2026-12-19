# Section 6: the baseline rule vs buying and holding SPY, through 2008 and 2009.
# Prints a table and saves a chart to Results/2008_baseline_vs_hold.png.
# python Src/compare_results.py    (do the "Guess" task in TODO Section 6 BEFORE you run this)

from pathlib import Path

import matplotlib.pyplot as plt

from backtest_engine import START_VALUE, load_prices, run_backtest
from baseline_agent import decide
from metrics import max_drawdown, sharpe
from simple_deciders import always_buy

OUTPUT_FILE = Path(__file__).resolve().parent.parent / "Results" / "2008_baseline_vs_hold.png"
START, END = "2008-01-01", "2009-12-31"
DECIDERS = {  # name: (decider, line colour)
    "Baseline rule": (decide, "#257de0"),
    "Buy and hold": (always_buy, "#f47230"),
}


if __name__ == "__main__":
    data = load_prices("SPY")
    results = {name: run_backtest(data, decider, START, END) for name, (decider, _) in DECIDERS.items()}

    print(f"SPY, {START} to {END}, starting with ${START_VALUE:,}\n")
    print(f"{'':<15}{'Final value':>13}{'Total return':>14}{'Sharpe':>8}{'Max drawdown':>14}{'Switches':>10}")
    for name, result in results.items():
        final = result["Value"].iloc[-1]
        print(f"{name:<15}{final:>13,.2f}{final / START_VALUE - 1:>14.1%}{sharpe(result['Return']):>8.2f}"
              f"{max_drawdown(result['Value']):>14.1%}{result['Switch'].sum():>10}")

    fig, ax = plt.subplots(figsize=(10, 5))
    for name, result in results.items():
        colour = DECIDERS[name][1]
        ax.plot(result["Date"], result["Value"], color=colour, linewidth=2, label=name)
        ax.annotate(name, (result["Date"].iloc[-1], result["Value"].iloc[-1]), xytext=(6, 0),
                    textcoords="offset points", va="center", color="#333333")  # label at the end of each line
    ax.axhline(START_VALUE, color="#999999", linewidth=0.8, linestyle="--")  # the starting $10,000

    ax.set_title("Baseline rule vs buy and hold, SPY 2008–2009 (starting with $10,000)", loc="left")
    ax.set_ylabel("Value of the money (USD)")
    ax.legend(frameon=False, loc="lower left")
    ax.grid(axis="y", color="#e5e4e0", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(x=0.12)  # room for the end labels

    fig.tight_layout()
    fig.savefig(OUTPUT_FILE, dpi=200)
    print(f"\nSaved {OUTPUT_FILE}")
