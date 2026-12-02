# Test: does the look-ahead alarm catch a decider that peeks at tomorrow's price?
# python Src/test_cheating.py

from backtest_engine import load_prices, run_backtest
from baseline_agent import decide
from lookahead_alarm import LookAheadError
from simple_deciders import always_buy, cheating_decider

START, END = "2008-01-01", "2008-06-30"


def stopped_by_alarm(decider, data):
    """Run the decider through the engine. Return the alarm's message if it was stopped, or None if not."""
    try:
        run_backtest(data, decider, START, END)
    except LookAheadError as alarm:
        return str(alarm)
    return None


if __name__ == "__main__":
    data = load_prices("SPY")

    message = stopped_by_alarm(cheating_decider, data)
    results = [message is not None]
    print(f"{'PASSED' if message else 'FAILED'}  cheating decider was stopped: {message or 'the alarm did NOT fire'}")

    for name, decider in [("always_buy", always_buy), ("baseline rule", decide)]:
        message = stopped_by_alarm(decider, data)
        results.append(message is None)
        print(f"{'PASSED' if message is None else 'FAILED'}  {name} ran without the alarm"
              + (f": {message}" if message else ""))

    print(f"\n{sum(results)} of {len(results)} tests passed.")
    if not all(results):
        raise SystemExit(1)
