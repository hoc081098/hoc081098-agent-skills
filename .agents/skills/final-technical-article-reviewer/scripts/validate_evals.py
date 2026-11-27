#!/usr/bin/env python3
"""Validate the bundled skill-evaluation manifest and fixture coverage."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any


SKILL_NAME = "final-technical-article-reviewer"
REQUIRED_BEHAVIOR_TAGS = {
    "must-fix-detection",
    "false-positive-control",
    "inaccessible-visual",
}
REQUIRED_ACTIVATION_CATEGORIES = {
    "direct",
    "indirect",
    "incomplete",
    "edge",
    "negative",
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def require_non_empty_string(value: Any, location: str) -> None:
    require(isinstance(value, str) and bool(value.strip()), f"{location} must be a non-empty string")


def require_string_list(value: Any, location: str, *, allow_empty: bool = False) -> None:
    require(isinstance(value, list), f"{location} must be a list")
    if not allow_empty:
        require(bool(value), f"{location} must not be empty")
    for index, item in enumerate(value):
        require_non_empty_string(item, f"{location}[{index}]")


def validate_fixture(eval_dir: Path, relative_path: str, location: str) -> None:
    fixture = (eval_dir / relative_path).resolve()
    eval_root = eval_dir.resolve()
    require(
        os.path.commonpath([str(eval_root), str(fixture)]) == str(eval_root),
        f"{location} escapes the eval directory: {relative_path}",
    )
    require(fixture.is_file(), f"{location} does not exist: {relative_path}")


def load_manifest(skill_root: Path) -> dict[str, Any]:
    manifest_path = skill_root / "evals" / "evals.json"
    require(manifest_path.is_file(), f"missing manifest: {manifest_path}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"cannot load {manifest_path}: {error}")
    require(isinstance(manifest, dict), "eval manifest root must be an object")
    return manifest


def main() -> None:
    skill_root = Path(__file__).resolve().parents[1]
    eval_dir = skill_root / "evals"
    manifest = load_manifest(skill_root)

    require(manifest.get("format") == "skill-eval-suite/v1", "unsupported eval format")
    require(manifest.get("skill") == SKILL_NAME, f"skill must be {SKILL_NAME}")

    behavior_cases = manifest.get("behavior_cases")
    activation_cases = manifest.get("activation_cases")
    require(isinstance(behavior_cases, list) and behavior_cases, "behavior_cases must be non-empty")
    require(isinstance(activation_cases, list) and activation_cases, "activation_cases must be non-empty")

    seen_ids: set[str] = set()
    behavior_tags: set[str] = set()

    for index, case in enumerate(behavior_cases):
        location = f"behavior_cases[{index}]"
        require(isinstance(case, dict), f"{location} must be an object")

        case_id = case.get("id")
        require_non_empty_string(case_id, f"{location}.id")
        require(case_id not in seen_ids, f"duplicate eval id: {case_id}")
        seen_ids.add(case_id)

        prompt = case.get("prompt")
        require_non_empty_string(prompt, f"{location}.prompt")
        require(f"${SKILL_NAME}" in prompt, f"{location}.prompt must explicitly invoke ${SKILL_NAME}")

        files = case.get("files")
        require_string_list(files, f"{location}.files")
        for file_index, relative_path in enumerate(files):
            validate_fixture(eval_dir, relative_path, f"{location}.files[{file_index}]")

        tags = case.get("tags")
        require_string_list(tags, f"{location}.tags")
        behavior_tags.update(tags)

        checks = case.get("automated_checks")
        require(isinstance(checks, dict), f"{location}.automated_checks must be an object")
        require_string_list(checks.get("contains_all"), f"{location}.automated_checks.contains_all")
        require_string_list(
            checks.get("not_contains"),
            f"{location}.automated_checks.not_contains",
            allow_empty=True,
        )

        grading = case.get("human_grading")
        require(isinstance(grading, list) and grading, f"{location}.human_grading must be non-empty")
        weight_total = 0
        for grade_index, grade in enumerate(grading):
            grade_location = f"{location}.human_grading[{grade_index}]"
            require(isinstance(grade, dict), f"{grade_location} must be an object")
            weight = grade.get("weight")
            require(isinstance(weight, int) and weight > 0, f"{grade_location}.weight must be a positive integer")
            require_non_empty_string(grade.get("criterion"), f"{grade_location}.criterion")
            weight_total += weight
        require(weight_total == 100, f"{location}.human_grading weights must total 100, got {weight_total}")

    missing_tags = REQUIRED_BEHAVIOR_TAGS - behavior_tags
    require(not missing_tags, f"missing required behavior coverage tags: {sorted(missing_tags)}")

    activation_categories: set[str] = set()
    trigger_values: set[bool] = set()
    for index, case in enumerate(activation_cases):
        location = f"activation_cases[{index}]"
        require(isinstance(case, dict), f"{location} must be an object")

        case_id = case.get("id")
        require_non_empty_string(case_id, f"{location}.id")
        require(case_id not in seen_ids, f"duplicate eval id: {case_id}")
        seen_ids.add(case_id)

        require_non_empty_string(case.get("prompt"), f"{location}.prompt")
        require_non_empty_string(case.get("expected_behavior"), f"{location}.expected_behavior")

        category = case.get("category")
        require_non_empty_string(category, f"{location}.category")
        activation_categories.add(category)

        should_trigger = case.get("should_trigger")
        require(type(should_trigger) is bool, f"{location}.should_trigger must be a boolean")
        trigger_values.add(should_trigger)

    missing_categories = REQUIRED_ACTIVATION_CATEGORIES - activation_categories
    require(not missing_categories, f"missing activation categories: {sorted(missing_categories)}")
    require(trigger_values == {False, True}, "activation cases must include positive and negative examples")

    print(
        f"Validated {len(behavior_cases)} behavior cases, "
        f"{len(activation_cases)} activation cases, and {len(seen_ids)} unique ids."
    )


if __name__ == "__main__":
    main()
