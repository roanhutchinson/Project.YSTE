# Test the two statistics on tiny made-up numbers where the right answer is already known.
# python Src/test_stats.py

from math import isclose

from stats import bootstrap_range, wilcoxon_test


def check(name, ok, detail):
    print(f"{'PASSED' if ok else 'FAILED'}  {name}: {detail}")
    return ok


# A beats B in all 10 windows, by 1, 2, ... 10.
# Only 1 of the 1,024 ways to give the 10 differences + or - signs is "all +", and 1 is "all -",
# so p = 2 / 1024 = 0.001953125.
a = [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
b = [10] * 10
p_all_wins = wilcoxon_test(a, b)

# A and B win equally: +1, -1, +2, -2, +3, -3. No difference at all, so p = 1.
p_even = wilcoxon_test([1, 0, 2, 0, 3, 0], [0, 1, 0, 2, 0, 3])

# Every difference is exactly 0.5, so every bootstrap average is 0.5.
flat_low, flat_high = bootstrap_range([1.5] * 8, [1.0] * 8)

# Differences 1 to 10 (average 5.5). The range must include 5.5 and must not include 0.
low, high = bootstrap_range(a, b)
again = bootstrap_range(a, b)

results = [
    check("wilcoxon, A wins every window", isclose(p_all_wins, 2 / 1024), f"p = {p_all_wins:.6f}, expected 0.001953"),
    check("wilcoxon, no difference", isclose(p_even, 1.0), f"p = {p_even:.6f}, expected 1.000000"),
    check("bootstrap, every difference 0.5", isclose(flat_low, 0.5) and isclose(flat_high, 0.5),
          f"range {flat_low:.3f} to {flat_high:.3f}, expected 0.500 to 0.500"),
    check("bootstrap, range includes the average 5.5 but not 0", low < 5.5 < high and low > 0,
          f"range {low:.3f} to {high:.3f}"),
    check("bootstrap, same seed gives the same range", (low, high) == again, f"{again[0]:.3f} to {again[1]:.3f}"),
]

print(f"\n{sum(results)} of {len(results)} tests passed.")
if not all(results):
    raise SystemExit(1)
