# The AI runs: the single agent and the team on the test windows, several windows at a time.
#   python Src/run_full.py --test     team test: the team on the 3 SPY test windows (about $1.40)
#   python Src/run_full.py            full run: single agent + team, all 108 windows, repeat 1 (about $62)
#   python Src/run_full.py --final    the 2024 windows, ONCE, at the very end (PROTOCOL.md #3)
# Add --dry-run to check any of them for free, --repeat 2 for a later repeat, --per-minute N for the rate limit.
# If it stops (internet, money, rate limit), run the same command again: saved windows are skipped.

import argparse
import threading
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

import ask_agent
from backtest_engine import DECIDE_EVERY, load_prices, run_backtest
from multi_agent import ROLES, make_team
from run_baseline import TICKERS, test_windows
from save_results import RESULTS_DIR, save_results
from single_agent import make_single_agent

RUN_NAME = "full_run"
SPEND_CAP_EUR = 57.00  # about $65.50, so the run stops before the $67.93 Console balance runs out
FINAL_RUN_NAME = "final_run"  # the 2024 windows are recorded separately
FINAL_SPEND_CAP_EUR = 2.55     # a bit under the $3.18 Console balance on 21 Dec. Raise to 5.00 after topping up.
WORKERS = 16          # windows running at the same time
TEST_WINDOWS = [("SPY", "2008-07-01", "2008-12-31"), ("SPY", "2013-01-01", "2013-06-30"),
                ("SPY", "2020-01-01", "2020-06-30")]
FINAL_WINDOWS = [(t, s, e) for t in TICKERS for s, e in [("2024-01-01", "2024-06-30"), ("2024-07-01", "2024-12-31")]]

stop = threading.Event()  # set after the first failure, so no new windows start


def result_path(folder, ticker, start):
    return RESULTS_DIR / folder / f"{folder}_{ticker}_{start}.csv"


def run_one(arm, folder, ticker, start, end, data, run_name, dry_run):
    """Run one decider on one window and save it. The team's 4 votes per decision are saved too."""
    if result_path(folder, ticker, start).exists():
        return "skipped"
    if stop.is_set():
        return "not started"
    decider = make_single_agent(run_name, dry_run) if arm == "single" else make_team(run_name, dry_run)
    result = run_backtest(data, decider, start, end)

    if arm == "team":
        decision_dates = result["Date"].iloc[::DECIDE_EVERY].tolist()
        votes = [[vote for _, vote, _ in decision] for decision in decider.votes_log]
        if len(votes) != len(decision_dates) or any(len(v) != len(ROLES) for v in votes):
            raise RuntimeError(f"team votes don't match the decisions ({ticker} {start})")
        table = pd.DataFrame(votes, columns=ROLES)
        table.insert(0, "Date", decision_dates)
        (RESULTS_DIR / folder / "votes").mkdir(parents=True, exist_ok=True)
        table.to_csv(RESULTS_DIR / folder / "votes" / f"votes_{ticker}_{start}.csv", index=False)

    save_results(result, folder, ticker, start)  # saved last: if this file exists, the window is complete
    return f"${result['Value'].iloc[-1]:,.0f}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true", help="team only, on the 3 SPY test windows")
    parser.add_argument("--final", action="store_true", help="the 2024 windows (only at the very end)")
    parser.add_argument("--dry-run", action="store_true", help="no AI calls, costs nothing")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--per-minute", type=int, default=600, help="calls per minute (the Console limit is 10,000)")
    parser.add_argument("--workers", type=int, default=WORKERS, help="windows at the same time (fewer = less wasted if the cap stops it)")
    args = parser.parse_args()

    cap = FINAL_SPEND_CAP_EUR if args.final else SPEND_CAP_EUR
    ask_agent.SPEND_CAP_EUR = cap
    ask_agent.CALLS_PER_MINUTE = None if args.dry_run else args.per_minute
    run_name = (FINAL_RUN_NAME if args.final else RUN_NAME) + ("_dry" if args.dry_run else "")
    suffix = f"_r{args.repeat}" + ("_dry" if args.dry_run else "")

    if args.test:
        jobs = [("team", t, s, e) for t, s, e in TEST_WINDOWS]
    else:
        windows = FINAL_WINDOWS if args.final else [(t, s, e) for t in TICKERS for s, e in test_windows()]
        jobs = [(arm, t, s, e) for arm in ("single", "team") for t, s, e in windows]

    data = {t: load_prices(t) for t in TICKERS}
    print(f"{len(jobs)} windows to do, {args.workers} at a time, at most {args.per_minute} calls a minute, "
          f"spending cap €{cap:.2f}" + ("   DRY RUN" if args.dry_run else ""), flush=True)

    counts = {"done": 0, "skipped": 0, "not started": 0, "failed": 0}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_one, arm, arm + suffix, t, s, e, data[t], run_name, args.dry_run):
                   (arm, t, s) for arm, t, s, e in jobs}
        for future in futures:
            arm, t, s = futures[future]
            try:
                outcome = future.result()
            except Exception as e:
                counts["failed"] += 1
                stop.set()
                print(f"  FAILED {arm} {t} {s}: {e}", flush=True)
                continue
            if outcome in ("skipped", "not started"):
                counts[outcome] += 1
            else:
                counts["done"] += 1
                print(f"  {arm:<7}{t:<5}{s}  {outcome}   (spent so far €{ask_agent.total_cost_eur(run_name):.2f})",
                      flush=True)

    spent = ask_agent.total_cost_eur(run_name)
    failed = counts["failed"]
    print(f"\nFinished: {counts['done']} done now, {counts['skipped']} already done, "
          f"{counts['not started']} not started, {failed} failed. "
          f"Total spent in '{run_name}': €{spent:.2f} (about ${spent / ask_agent.EUR_PER_USD:.2f}).")
    if failed:
        print("Something stopped the run. Fix it (or top up), then run the same command again: it carries on.")


if __name__ == "__main__":
    main()
