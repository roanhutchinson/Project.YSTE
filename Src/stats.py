# The two statistics for Section 9 (PROTOCOL.md "main comparisons").
# Both compare two deciders window by window, e.g. the Sharpe ratio of the single agent and the baseline
# in each of the 108 test windows.

import numpy as np
from scipy.stats import wilcoxon

BOOTSTRAP_ROUNDS = 10_000
BOOTSTRAP_SEED = 42  # fixed, so the range comes out the same every time


def wilcoxon_test(scores_a, scores_b):
    """Wilcoxon signed-rank test (PROTOCOL.md #8). Returns the p-value.

    The two lists must be in the same window order. p < 0.05 means the difference counts as real.
    Windows where the two scores are exactly equal are left out (the usual rule).
    """
    return float(wilcoxon(scores_a, scores_b).pvalue)


def bootstrap_range(scores_a, scores_b, rounds=BOOTSTRAP_ROUNDS, seed=BOOTSTRAP_SEED):
    """95% bootstrap confidence range for the average difference (a - b). Returns (low, high).

    It picks windows at random (the same window can be picked more than once), works out the
    average difference, and does that 10,000 times. The middle 95% of those averages is the range.
    If the range does not include 0, a is really better (or worse) than b.
    """
    differences = np.array(scores_a) - np.array(scores_b)
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, len(differences), size=(rounds, len(differences)))
    averages = differences[picks].mean(axis=1)
    low, high = np.percentile(averages, [2.5, 97.5])
    return float(low), float(high)
