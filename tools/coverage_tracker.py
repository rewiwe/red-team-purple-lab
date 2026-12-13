#!/usr/bin/env python3
"""Turn purple-team exercise results into a detection-coverage report.

Usage:
    python3 tools/coverage_tracker.py examples/exercise-results.json

Input: JSON list of results, each with:
    technique   ATT&CK ID, e.g. "T1059.001"
    name        technique name
    status      "detected" | "partial" | "missed"
    minutes_to_detect   number, required when status is detected/partial
    notes       optional free text

Output: Markdown table + coverage summary (detected = 1, partial = 0.5).
"""

import json
import sys
from pathlib import Path

SCORES = {"detected": 1.0, "partial": 0.5, "missed": 0.0}
ICONS = {"detected": "✅", "partial": "🟡", "missed": "❌"}


def validate(results):
    for r in results:
        if r.get("status") not in SCORES:
            raise ValueError(f"{r.get('technique', '?')}: status must be one of {sorted(SCORES)}")
        if r["status"] in ("detected", "partial") and not isinstance(r.get("minutes_to_detect"), (int, float)):
            raise ValueError(f"{r.get('technique', '?')}: minutes_to_detect required when {r['status']}")
    return results


def coverage(results):
    if not results:
        return 0.0
    return sum(SCORES[r["status"]] for r in results) / len(results) * 100


def render(results):
    lines = [
        "| Technique | Name | Result | Time to detect | Notes |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in results:
        ttd = f"{r['minutes_to_detect']} min" if r["status"] in ("detected", "partial") else "—"
        lines.append(
            f"| {r['technique']} | {r.get('name', '')} | {ICONS[r['status']]} {r['status']} "
            f"| {ttd} | {r.get('notes', '')} |"
        )
    detected = sum(1 for r in results if r["status"] == "detected")
    partial = sum(1 for r in results if r["status"] == "partial")
    missed = sum(1 for r in results if r["status"] == "missed")
    lines += [
        "",
        f"**Coverage: {coverage(results):.0f}%** "
        f"({detected} detected, {partial} partial, {missed} missed, {len(results)} techniques tested)",
    ]
    gaps = [r["technique"] for r in results if r["status"] == "missed"]
    if gaps:
        lines.append(f"**Gaps to fix and retest:** {', '.join(gaps)}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__.splitlines()[3].strip(), file=sys.stderr)
        return 2
    try:
        results = validate(json.loads(Path(argv[0]).read_text(encoding="utf-8")))
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(render(results), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
