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


def turnover(positions):
    count = 0
    previous = 0 
    for p in positions:
        if p!= previous:
            count +=1
        previous = p

    return count


def copy_rate(votes, changes):
    """Share of votes that copy the price move: 1 after a rise, 0 after a fall.

    `votes` and `changes` are lists of the same length, one item per decision.
    Each change is the price on the decision day minus the price N trading days before.
    A flat price (change exactly 0) is skipped.
    """
    copied = 0
    counted = 0
    for vote, change in zip(votes, changes):
        if change == 0:
            continue
        counted += 1
        if (vote == 1 and change > 0) or (vote == 0 and change < 0):
            copied += 1
    if counted == 0:
        return 0.0
    return copied / counted


def recency(votes, changes_5, changes_60):
    """Recency bias = copy rate using the last 5 trading days - copy rate using the last 60 trading days.

    Above 0: the votes follow the last week more than the longer trend.
    """
    return copy_rate(votes, changes_5) - copy_rate(votes, changes_60)


def herding(team_votes):
    """Herding bias = agreement rate - chance agreement.

    `team_votes` has one item per decision: the 4 votes in team order
    [analyst, risk manager, contrarian, portfolio manager].
    Everyone after the analyst is checked. A member "agrees" when its vote matches
    the majority of the votes before it. If the earlier votes are a tie, that vote is skipped.
    """
    agreed = 0
    checked = 0
    for votes in team_votes:
        for k in range(1, len(votes)):
            earlier = votes[:k]
            ones = sum(earlier)
            zeros = len(earlier) - ones
            if ones == zeros:
                continue
            majority = 1 if ones > zeros else 0
            checked += 1
            if votes[k] == majority:
                agreed += 1
    if checked == 0:
        return 0.0

    all_votes = [vote for votes in team_votes for vote in votes]
    p = sum(all_votes) / len(all_votes)  # share of all team votes that are 1
    chance = p * p + (1 - p) * (1 - p)
    return agreed / checked - chance
