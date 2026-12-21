# The random decider: a coin flip that switches about as often as the baseline rule (PROTOCOL.md, arm 3).
# It ignores the prices completely. It is the "luck" control group.

from pathlib import Path

import pandas as pd

from backtest_engine import DECIDE_EVERY

BASELINE_DIR = Path(__file__).resolve().parent.parent / "Results" / "baseline"


def baseline_switch_chance():
    """How often the baseline rule switches at a decision, not counting each window's first decision."""
    decisions = 0
    switches = 0
    for path in sorted(BASELINE_DIR.glob("baseline_*.csv")):
        if "_2024-" in path.name:  # the kept-back 2024 windows must not change the coin
            continue
        table = pd.read_csv(path)
        decision_days = table.iloc[::DECIDE_EVERY]        # the rows where a decision was made
        decisions += len(decision_days) - 1               # skip the first decision
        switches += decision_days["Switch"].iloc[1:].sum()
    return switches / decisions


def make_random_decider(rng, switch_chance):
    """Make a fresh random decider for one window.

    First decision: a fair coin flip (1 = own the fund, 0 = cash).
    Every later decision: switch with probability `switch_chance`, otherwise keep the same position.
    `rng` is a random.Random with a fixed seed, so the same seed always gives the same choices.
    """
    position = None

    def decide(past_prices):
        nonlocal position
        if position is None:
            position = rng.randint(0, 1)
        elif rng.random() < switch_chance:
            position = 1 - position
        return position

    return decide
