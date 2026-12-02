# Scores for one window. The exact formulas are in docs/METRICS.md.

from math import sqrt
from statistics import mean, stdev

from backtest_engine import START_VALUE

TRADING_DAYS_PER_YEAR = 252


def sharpe(returns):
    """Yearly Sharpe ratio: mean daily return / sample standard deviation * sqrt(252). Risk-free rate = 0."""
    returns = list(returns)
    if len(returns) < 2:
        return 0.0
    spread = stdev(returns)  # sample standard deviation
    if spread == 0:
        return 0.0  # e.g. holding cash the whole time
    return mean(returns) / spread * sqrt(TRADING_DAYS_PER_YEAR)


def max_drawdown(values, start_value=START_VALUE):
    """Biggest fall from a high point, as a number from 0 to 1. The starting money counts as the first high point."""
    peak = start_value
    biggest = 0.0
    for value in values:
        peak = max(peak, value)
        drop = (peak - value) / peak
        biggest = max(biggest, drop)
    return biggest


# turnover() goes here: Roan writes this.
