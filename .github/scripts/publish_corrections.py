#!/usr/bin/env python3
"""Adds a reviewed correction to corrections.json, and records who approved it.

corrections.json holds every correction and is the file the site fetches. A
pull request does not touch it: it carries what it changes in a file of its
own, corrections/<id>.json, so that two pending pull requests never conflict.
Once one is merged, its file is folded into corrections.json here and removed.

Run after a correction pull request is merged (APPROVER, ISSUE_NUM and PR_NUM
set): the record that came from that issue is stamped with the reviewer who
merged it. Run without them, it only folds the files that are there.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

CORRECTIONS = Path("corrections")
AGGREGATE = Path("corrections.json")


def merged(rec: dict | None, change: dict) -> dict:
    """What is recorded for a notice once `change` is added to it. Two corrections
    touching different fields of one notice both survive."""
    rec = dict(rec or {})
    # An approval covers the values the reviewer saw. Any later change to the
    # notice needs its own, so the old one is dropped rather than carried over.
    for k in ("approved_by", "approved_at", "approved_in"):
        rec.pop(k, None)
    fields = {**rec.get("fields", {}), **change.get("fields", {})}
    rec.update(change, fields=fields)
    if change.get("crop") is not None:
        rec.setdefault("crop_status", "corrected")
    if change.get("crop_status") in ("rejected", "unreviewed"):
        rec.pop("crop", None)
    return rec


def read_aggregate() -> dict:
    return json.loads(AGGREGATE.read_text(encoding="utf-8")) if AGGREGATE.exists() else {}


def write_aggregate(agg: dict) -> None:
    AGGREGATE.write_text(json.dumps(agg, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                         encoding="utf-8")


def fold() -> None:
    agg, files = read_aggregate(), sorted(CORRECTIONS.glob("*.json"))
    for f in files:
        agg[f.stem] = merged(agg.get(f.stem), json.loads(f.read_text(encoding="utf-8")))
    write_aggregate(agg)
    for f in files:
        f.unlink()


def stamp_approval(approver: str, issue: int, pr: int) -> list[str]:
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    stamped = []
    for f in sorted(CORRECTIONS.glob("*.json")):
        rec = json.loads(f.read_text(encoding="utf-8"))
        if rec.get("source_issue") != issue or rec.get("approved_in") == pr:
            continue
        rec.update(approved_by=approver, approved_at=now, approved_in=pr)
        f.write_text(json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                     encoding="utf-8")
        stamped.append(f.stem)
    return stamped


def main() -> int:
    approver = os.environ.get("APPROVER")
    issue, pr = os.environ.get("ISSUE_NUM", ""), os.environ.get("PR_NUM", "")
    if approver and issue.isdigit() and pr.isdigit():
        stamped = stamp_approval(approver, int(issue), int(pr))
        print(f"approved by {approver}: {', '.join(stamped) or 'no record from #' + issue}")
    fold()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
