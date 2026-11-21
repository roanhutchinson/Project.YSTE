# Save one window's backtest table to a CSV file in Results/<name>/.
# Every decider (baseline, single agent, team) uses this, so all result files have the same format.

from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "Results"


def save_results(result, name, ticker, start):
    """Write the table from run_backtest() to Results/<name>/<name>_<ticker>_<start>.csv. Return the path."""
    folder = RESULTS_DIR / name
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{name}_{ticker}_{start}.csv"
    result.to_csv(path, index=False)
    return path
