# Test each score on tiny made-up numbers where the right answer is already known.
# python Src/test_metrics.py

from math import isclose, sqrt

from metrics import herding, max_drawdown, recency, sharpe


def check(name, got, expected):
    ok = isclose(got, expected, abs_tol=1e-9)
    print(f"{'PASSED' if ok else 'FAILED'}  {name}: got {got:.6f}, expected {expected:.6f}")
    return ok


results = [
    # Sharpe
    check("sharpe, holding cash (all zeros)", sharpe([0, 0, 0, 0]), 0.0),
    check("sharpe, only one day", sharpe([0.01]), 0.0),
    # mean 0.01, sample std 0.01 -> 1 * sqrt(252)
    check("sharpe, returns 0.00 / 0.01 / 0.02", sharpe([0.00, 0.01, 0.02]), sqrt(252)),
    # mean -0.01, sample std 0.01 -> -sqrt(252)
    check("sharpe, losing returns", sharpe([0.00, -0.01, -0.02]), -sqrt(252)),

    # Max drawdown (start value given as 100 to keep the sums easy)
    check("drawdown, only going up", max_drawdown([110, 120, 130], start_value=100), 0.0),
    check("drawdown, flat", max_drawdown([100, 100], start_value=100), 0.0),
    check("drawdown, falls from the start", max_drawdown([90, 80], start_value=100), 0.20),
    # peak 200, falls to 150 (25%), recovers to 250, falls to 225 (10%) -> biggest is 25%
    check("drawdown, two dips", max_drawdown([200, 150, 250, 225], start_value=100), 0.25),

    # Recency (changes: + = price rose over the last N days, - = fell, 0 = flat)
    # 5-day: all 4 copied (1.0). 60-day: price always rose, so only the two 1s copy (0.5). 1.0 - 0.5
    check("recency, follows the last week", recency([1, 1, 0, 0], [2, 3, -1, -4], [5, 5, 5, 5]), 0.5),
    # Both copy rates are 0.5 -> no recency bias
    check("recency, no bias", recency([1, 0, 1, 0], [1, 1, 1, 1], [1, 1, 1, 1]), 0.0),
    # 5-day: first decision is flat, so skipped; the 0 after a fall copies (1.0). 60-day: 1 of 2 (0.5)
    check("recency, flat price skipped", recency([1, 0], [0, -2], [3, 3]), 0.5),

    # Herding (votes in order: analyst, risk manager, contrarian, portfolio manager)
    # Everyone agrees every time (6 of 6). Half the votes are 1, so chance is 0.5. 1.0 - 0.5
    check("herding, always agree", herding([[1, 1, 1, 1], [0, 0, 0, 0]]), 0.5),
    # Everyone always votes 1: agreement 1.0, chance 1.0 -> no herding beyond chance
    check("herding, everyone always 1", herding([[1, 1, 1, 1], [1, 1, 1, 1]]), 0.0),
    # Risk disagrees with [1]. Contrarian sees [1, 0], a tie, skipped. PM agrees with [1, 0, 1].
    # Agreement 1/2. p = 3/4, chance = 9/16 + 1/16 = 0.625. 0.5 - 0.625
    check("herding, tie skipped", herding([[1, 0, 1, 1]]), -0.125),
]

print(f"\n{sum(results)} of {len(results)} tests passed.")
if not all(results):
    raise SystemExit(1)
