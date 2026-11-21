# The lab notebook: every AI call (and every dry run) adds one line to Results/run_records/<run_name>.jsonl.

import hashlib
import json
from datetime import datetime
from pathlib import Path

RECORDS_DIR = Path(__file__).resolve().parent.parent / "Results" / "run_records"


def fingerprint(path):
    """A short code made from the file's exact contents. If one letter changes, the code changes."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def add_record(run_name, entry):
    """Add one entry (a dict) as one line of JSON, with the date and time it was written."""
    RECORDS_DIR.mkdir(parents=True, exist_ok=True)
    line = {"time": datetime.now().isoformat(timespec="seconds"), **entry}
    with open(RECORDS_DIR / f"{run_name}.jsonl", "a") as f:
        f.write(json.dumps(line) + "\n")


def total_cost_eur(run_name):
    """Add up the cost of every real call in this run so far. Dry runs cost nothing."""
    path = RECORDS_DIR / f"{run_name}.jsonl"
    if not path.exists():
        return 0.0
    with open(path) as f:
        entries = [json.loads(line) for line in f]
    return sum(e.get("cost_eur", 0.0) for e in entries if not e.get("dry_run"))
