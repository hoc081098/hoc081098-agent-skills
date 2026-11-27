#!/usr/bin/env python3
"""Run deterministic contract checks for one saved skill-eval report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def load_manifest(skill_root: Path) -> dict[str, Any]:
    manifest_path = skill_root / "evals" / "evals.json"
    try:
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: cannot load {manifest_path}: {error}", file=sys.stderr)
        raise SystemExit(2) from error


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check a saved review against one eval case's deterministic assertions."
    )
    parser.add_argument("case_id", help="behavior case id from evals/evals.json")
    parser.add_argument("output", type=Path, help="Markdown report produced by the skill")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    skill_root = Path(__file__).resolve().parents[1]
    manifest = load_manifest(skill_root)

    cases = manifest.get("behavior_cases", [])
    case = next((item for item in cases if item.get("id") == args.case_id), None)
    if case is None:
        valid_ids = ", ".join(sorted(item.get("id", "") for item in cases))
        print(f"ERROR: unknown case id {args.case_id!r}; valid ids: {valid_ids}", file=sys.stderr)
        raise SystemExit(2)

    try:
        output = args.output.read_text(encoding="utf-8")
    except OSError as error:
        print(f"ERROR: cannot read {args.output}: {error}", file=sys.stderr)
        raise SystemExit(2) from error

    checks = case["automated_checks"]
    missing = [needle for needle in checks["contains_all"] if needle not in output]
    forbidden = [needle for needle in checks["not_contains"] if needle in output]

    if missing or forbidden:
        print(f"Automated checks failed for {args.case_id}.", file=sys.stderr)
        for needle in missing:
            print(f"  MISSING: {needle!r}", file=sys.stderr)
        for needle in forbidden:
            print(f"  FORBIDDEN: {needle!r}", file=sys.stderr)
        raise SystemExit(1)

    print(f"Automated checks passed for {args.case_id}.")
    print("Human grading still required:")
    for item in case["human_grading"]:
        print(f"  [{item['weight']:>3}%] {item['criterion']}")


if __name__ == "__main__":
    main()
