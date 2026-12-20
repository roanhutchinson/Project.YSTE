# The lab notebook: every AI call (and every dry run) adds one line to Results/run_records/<run_name>.jsonl.
# Safe when several windows run at the same time (a lock stops two lines being written at once).

import hashlib
import json
import threading
from datetime import datetime
from pathlib import Path

RECORDS_DIR = Path(__file__).resolve().parent.parent / "Results" / "run_records"

_lock = threading.RLock()
_totals = {}  # run_name -> money spent so far, kept in memory so the file isn't re-read on every call


def fingerprint(path):
    """A short code made from the file's exact contents. If one letter changes, the code changes."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def _read_total(run_name):
    path = RECORDS_DIR / f"{run_name}.jsonl"
    if not path.exists():
        return 0.0
    with open(path) as f:
        entries = [json.loads(line) for line in f]
    return sum(e.get("cost_eur", 0.0) for e in entries if not e.get("dry_run"))


def add_record(run_name, entry):
    """Add one entry (a dict) as one line of JSON, with the date and time it was written."""
    with _lock:
        RECORDS_DIR.mkdir(parents=True, exist_ok=True)
        line = {"time": datetime.now().isoformat(timespec="seconds"), **entry}
        with open(RECORDS_DIR / f"{run_name}.jsonl", "a") as f:
            f.write(json.dumps(line) + "\n")
        if not entry.get("dry_run") and "cost_eur" in entry:
            _totals[run_name] = total_cost_eur(run_name) + entry["cost_eur"] if run_name in _totals \
                else _read_total(run_name)


def total_cost_eur(run_name):
    """Add up the cost of every real call in this run so far. Dry runs cost nothing."""
    with _lock:
        if run_name not in _totals:
            _totals[run_name] = _read_total(run_name)
        return _totals[run_name]
