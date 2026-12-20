# The team of 4 AIs as one decider (PROTOCOL.md #14). The portfolio manager's vote is the team's decision.
# Practice run, no AI calls, €0:  python Src/multi_agent.py
#
# TODO Section 8, "You (coding)": Roan writes the inside of team_decide(). Claude set up the rest.

from pathlib import Path

from ask_agent import ask_agent

INSTRUCTIONS = Path(__file__).resolve().parent.parent / "locked" / "multi_agent.md"
ROLES = ["Analyst", "Risk manager", "Contrarian", "Portfolio manager"]  # the order from PROTOCOL.md #14
# Each name must match a "## " heading in locked/multi_agent.md, e.g. "## Risk manager".


def make_team(run_name, dry_run=False):
    """Make a fresh team decider for one window. Every window starts in cash.
    team_decide.votes_log keeps every decision's (role, vote, reason) list, for the herding score."""
    position = 0
    votes_log = []

    def team_decide(past_prices):
        nonlocal position
        earlier = []  # the (role, vote, reason) of every team member who has already voted
        votes_log.append(earlier)  # (Claude) keeps this decision's votes for the herding score

        # ---- YOUR CODE STARTS HERE ----
        # Hint 1: go through ROLES one at a time, in order (a for loop).
        # Hint 2: ask each one with ask_agent(). Look at single_agent.py: it needs the same things,
        #         plus role=... (which role is speaking) and earlier=... (what the others said).
        # Hint 3: ask_agent() gives back two things: vote, reason. Add (role, vote, reason) to `earlier`,
        #         so the next role can see it.
        # Hint 4: after the loop, the last vote is the portfolio manager's. That's the team's decision.
        #         Save it in `position` (so next week the team knows what it holds), then return it.

        # ---- YOUR CODE ENDS HERE ----

    team_decide.votes_log = votes_log
    return team_decide


if __name__ == "__main__":
    # Practice: one decision on the first day of Jan-Jun 2008, as a dry run (no AI, €0).
    # It works even before locked/multi_agent.md is written.
    from backtest_engine import load_prices
    from run_record import RECORDS_DIR

    data = load_prices("SPY")
    day = data.index[data["Date"] >= "2008-01-01"][0]
    record = RECORDS_DIR / "team_practice.jsonl"
    record.unlink(missing_ok=True)  # start the practice record fresh each time

    team_decide = make_team("team_practice", dry_run=True)
    decision = team_decide(data["Close"].tolist()[: day + 1])

    import json
    calls = [json.loads(line) for line in open(record)] if record.exists() else []
    print(f"The team's decision: {decision}   (in a dry run every vote just keeps the position, 0)")
    print(f"ask_agent() was called {len(calls)} times. It should be 4.")
    for call in calls:
        print(f"  - {call['role']}")
    if calls:
        print("\nThe last message (the portfolio manager's), last few lines:")
        print("\n".join(calls[-1]["message"].splitlines()[-6:]))
