# Test each score on tiny made-up numbers where the right answer is already known.
# python Src/test_metrics.py

from math import isclose, sqrt

from metrics import max_drawdown, sharpe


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
]

print(f"\n{sum(results)} of {len(results)} tests passed.")
if not all(results):
    raise SystemExit(1)
