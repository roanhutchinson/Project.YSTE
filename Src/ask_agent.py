# Ask the AI for one decision: own the fund (1) or hold cash (0), plus a one-sentence reason.
# The single agent and the team both use ask_agent(), so they are tested in exactly the same way.
# Dry run (no API call, no key needed, costs nothing): python Src/ask_agent.py --dry-run

import json
import sys
import threading
import time
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from run_record import add_record, fingerprint, total_cost_eur

PROJECT = Path(__file__).resolve().parent.parent

MODEL = "claude-sonnet-5-5"  # PROTOCOL.md #9. No back-up model is ever used (#17).
EFFORT = "medium"            # low, medium or high. Chosen from the 2005 test (#17): medium.
MAX_TOKENS = 4000            # longest answer allowed (#17)
DAYS_SHOWN = 120             # PROTOCOL.md #12
SPEND_CAP_EUR = 5.00         # a run stops before a call if it has already cost this much (run_full.py raises it)
CALLS_PER_MINUTE = None      # set by run_full.py to stay under the Console's rate limit (None = no limit)
RETRIES = 8                  # waits and tries again when the API is busy or the rate limit is hit

USD_PER_MILLION_IN = 2.00    # claude-sonnet-5-5 price per million input tokens
USD_PER_MILLION_OUT = 10.00  # ... and per million output tokens (thinking counts as output)
EUR_PER_USD = 0.87           # rough exchange rate. Check today's rate.

REPLY_RULES = (
    "Reply with a vote and a reason. "
    "vote: 1 means own the fund until the next decision, 0 means hold cash until the next decision. "
    "reason: one sentence."
)
REPLY_SCHEMA = {  # the API forces the reply into exactly this shape
    "type": "object",
    "properties": {
        "vote": {"type": "integer", "enum": [0, 1]},
        "reason": {"type": "string"},
    },
    "required": ["vote", "reason"],
    "additionalProperties": False,
}


class AgentError(Exception):
    """Something went wrong. The run stops, and no vote is made up (PROTOCOL.md #17)."""


def price_message(past_prices, position, earlier=None):
    """The message the AI sees: the last 120 prices scaled so Day 1 = 100, then what it holds.
    Team only: `earlier` is a list of (role, vote, reason) from the team members before this one."""
    recent = past_prices[-DAYS_SHOWN:]
    lines = [f"Day {n}: {price / recent[0] * 100:.2f}" for n, price in enumerate(recent, start=1)]
    holding = "You currently own the fund." if position == 1 else "You currently hold cash."
    intro = f"Here are the last {len(recent)} trading days of a fund's price, scaled so that Day 1 = 100."
    message = intro + "\n" + "\n".join(lines) + "\n\n" + holding
    if earlier:
        said = [f"{role}: vote {vote}. {reason}" for role, vote, reason in earlier]
        message += "\n\nWhat your teammates said before you:\n" + "\n".join(said)
    return message


def role_instructions(text, role):
    """Team only: the part of the instructions file under the heading "## <role>", up to the next heading."""
    section = []
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line[3:].strip().lower() == role.lower()
            continue
        if inside:
            section.append(line)
    if not "".join(section).strip():
        raise AgentError(f'No "## {role}" section (or it is empty) in the instructions file.')
    return "\n".join(section).strip()


def check_frozen(instructions_path):
    """Refuse to call the AI unless the instructions file has text and is listed under LOCKED in CLAUDE.md."""
    path = Path(instructions_path).resolve()
    if not path.read_text().strip():
        raise AgentError(f"{path.name} is empty. Write and freeze the instructions first.")
    claude_md = (PROJECT / "CLAUDE.md").read_text()
    locked_part = claude_md.split("## LOCKED", 1)[-1]
    if str(path.relative_to(PROJECT)) not in locked_part:
        raise AgentError(f"{path.relative_to(PROJECT)} is not under LOCKED in CLAUDE.md. Freeze it first.")


_client = None
_client_lock = threading.Lock()
_pace_lock = threading.Lock()
_next_call = 0.0


def get_client():
    """One connection to the API, shared by every window that is running."""
    global _client
    with _client_lock:
        if _client is None:
            load_dotenv(PROJECT / ".env")  # puts ANTHROPIC_API_KEY into the environment. The key is never saved.
            _client = anthropic.Anthropic(max_retries=RETRIES)
        return _client


def wait_for_turn():
    """Space the calls out so there are never more than CALLS_PER_MINUTE in a minute."""
    global _next_call
    if not CALLS_PER_MINUTE:
        return
    with _pace_lock:
        now = time.monotonic()
        start = max(now, _next_call)
        _next_call = start + 60 / CALLS_PER_MINUTE
    time.sleep(start - now)


def cost_eur(input_tokens, output_tokens):
    usd = input_tokens / 1e6 * USD_PER_MILLION_IN + output_tokens / 1e6 * USD_PER_MILLION_OUT
    return usd * EUR_PER_USD


def ask_agent(instructions_path, past_prices, position, run_name, dry_run=False, effort=EFFORT,
              role=None, earlier=None):
    """Send one decision to the AI. Return (vote, reason). Every call is written to the run record.
    `effort` is only changed by the 2005 effort test; every real run uses EFFORT at the top of this file.
    Team only: `role` picks that role's section of the instructions; `earlier` is the votes before it."""
    instructions = Path(instructions_path).read_text().strip()
    if role and (instructions or not dry_run):  # a dry run with an empty file is allowed, for practice
        instructions = role_instructions(instructions, role)
    message = price_message(past_prices, position, earlier)
    entry = {
        "role": role,
        "dry_run": dry_run,
        "model": MODEL,
        "effort": effort,
        "max_tokens": MAX_TOKENS,
        "instructions_file": str(Path(instructions_path).resolve().relative_to(PROJECT)),
        "instructions_fingerprint": fingerprint(instructions_path),
        "position": position,
        "message": message,
    }

    if dry_run:
        # About 4 characters per token. The output guess is rough: the 2005 test measures the real number.
        guess_in = (len(instructions) + len(REPLY_RULES) + len(message)) // 4
        guess_out = 500
        entry.update(guess_input_tokens=guess_in, guess_output_tokens=guess_out,
                     guess_cost_eur=cost_eur(guess_in, guess_out))
        add_record(run_name, entry)
        return position, "DRY RUN: no call made, so the vote just keeps the same position"

    check_frozen(instructions_path)
    spent = total_cost_eur(run_name)
    if spent >= SPEND_CAP_EUR:
        raise AgentError(f"Spending cap reached: this run has cost €{spent:.2f} (cap €{SPEND_CAP_EUR:.2f}).")

    wait_for_turn()
    try:
        response = get_client().messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=instructions + "\n\n" + REPLY_RULES,
            messages=[{"role": "user", "content": message}],
            output_config={"effort": effort, "format": {"type": "json_schema", "schema": REPLY_SCHEMA}},
        )
    except anthropic.APIError as e:  # the SDK has already retried RETRIES times for busy or network errors
        add_record(run_name, {**entry, "error": f"{type(e).__name__}: {e}"})
        raise AgentError(f"The API call failed: {type(e).__name__}. See the run record.") from e

    usage = response.usage
    entry.update(
        request_id=response._request_id,
        stop_reason=response.stop_reason,
        input_tokens=usage.input_tokens,
        output_tokens=usage.output_tokens,
        cost_eur=cost_eur(usage.input_tokens, usage.output_tokens),
    )
    if response.stop_reason != "end_turn":  # e.g. "refusal" or "max_tokens"
        add_record(run_name, {**entry, "error": f"stop_reason was {response.stop_reason}"})
        raise AgentError(f"The AI did not finish normally (stop_reason: {response.stop_reason}).")

    text = next(block.text for block in response.content if block.type == "text")
    reply = json.loads(text)
    entry.update(reply=text, vote=reply["vote"], reason=reply["reason"])
    add_record(run_name, entry)
    return reply["vote"], reply["reason"]


if __name__ == "__main__":
    if "--dry-run" not in sys.argv:
        raise SystemExit("Only the dry run can be started from here: python Src/ask_agent.py --dry-run")

    from backtest_engine import load_prices

    instructions_path = PROJECT / "locked" / "single_agent.md"
    data = load_prices("SPY")
    day = data.index[data["Date"] >= "2008-01-01"][0]  # first decision day of the Jan-Jun 2008 window
    past_prices = data["Close"].tolist()[: day + 1]

    vote, reason = ask_agent(instructions_path, past_prices, position=0, run_name="dry_run", dry_run=True)

    instructions = instructions_path.read_text().strip() or "(your instructions from locked/single_agent.md go here)"
    print("=== WHAT THE AI WOULD BE TOLD (instructions) ===")
    print(instructions + "\n\n" + REPLY_RULES)
    print(f"\n=== THE MESSAGE (SPY, decision day {data.at[day, 'Date'].date()}, real date hidden from the AI) ===")
    print(price_message(past_prices, position=0))
    print("\n=== THE REPLY MUST LOOK LIKE ===")
    print('{"vote": 0 or 1, "reason": "one sentence"}')
    guess_in = (len(instructions) + len(REPLY_RULES) + len(price_message(past_prices, 0))) // 4
    print(f"\nModel {MODEL}, effort {EFFORT}, max {MAX_TOKENS} tokens.")
    print(f"Rough guess per call: {guess_in} input tokens + about 500 output = €{cost_eur(guess_in, 500):.4f}")
    print("DRY RUN: no call made, €0.00. One line added to Results/run_records/dry_run.jsonl")
