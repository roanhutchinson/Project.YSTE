# The single AI agent as a decider, just like decide() in baseline_agent.py.
# Each decision sends the last 120 prices and what it holds to one AI, using locked/single_agent.md.

from pathlib import Path

from ask_agent import ask_agent

INSTRUCTIONS = Path(__file__).resolve().parent.parent / "locked" / "single_agent.md"


def make_single_agent(run_name, dry_run=False):
    """Make a fresh single-agent decider for one window. Every window starts in cash."""
    position = 0

    def decide(past_prices):
        nonlocal position
        vote, reason = ask_agent(INSTRUCTIONS, past_prices, position, run_name, dry_run=dry_run)
        position = vote  # (a dry run just keeps the same position)
        return vote

    return decide
