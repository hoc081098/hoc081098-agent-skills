#!/usr/bin/env python3
"""Set up and check the bundled mobile code review evaluations."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


SKILL = Path(__file__).resolve().parents[1]
EVALS = SKILL / "evals"
GIT_ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
GIT_ENV.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)


def git(repo, *args):
    return subprocess.check_output(
        ["git", "--no-optional-locks", "-c", "user.name=Mobile Review Eval",
         "-c", "user.email=eval@example.invalid", "-c", "commit.gpgsign=false",
         "-c", f"core.hooksPath={os.devnull}", *args],
        cwd=repo, env=GIT_ENV,
    )


def require(condition, message):
    if not condition:
        raise ValueError(message)


def snapshot(repo):
    return {
        "head": git(repo, "rev-parse", "HEAD").decode().strip(),
        "diff": hashlib.sha256(git(repo, "diff", "--binary", "HEAD")).hexdigest(),
        "status": git(repo, "status", "--porcelain=v1", "--untracked-files=all").decode(),
    }


def setup(case, run):
    run.mkdir(parents=True, exist_ok=True)
    require(not any(run.iterdir()), f"Use an empty run directory: {run}")
    repo = run / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    (repo / "AGENTS.md").write_text(
        "# Review fixture\n\nReview the worktree diff against HEAD. The relevant source is provided. "
        "Use git diff --check for the available repository check. "
        "This source-only fixture has no build or test runner.\n", encoding="utf-8",
    )
    (repo / "README.md").write_text(f"# Inventory\n\n{case['intent']}\n", encoding="utf-8")
    for file in case["files"]:
        target = repo / file
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(EVALS / "fixtures" / file, target)

    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Establish review baseline")
    patch = EVALS / "patches" / f"{case['id']}.patch"
    git(repo, "apply", "--unidiff-zero", "--whitespace=error", str(patch))
    git(repo, "diff", "--check", "HEAD")
    changed = git(repo, "diff", "--name-only", "HEAD").decode().splitlines()
    require(changed and set(changed) <= set(case["files"]), f"{case['id']} has an invalid review diff")
    (run / "state.json").write_text(json.dumps({"case": case["id"], **snapshot(repo)}), encoding="utf-8")
    return repo


def score(cases, run, report):
    state = json.loads((run / "state.json").read_text(encoding="utf-8"))
    case = cases[state.pop("case")]
    repo = run / "repo"
    require(snapshot(repo) == state, "The review changed the fixture checkout")
    require(sorted(report["references"]) == sorted(case["expected_references"]),
            "The review loaded a different set of platform references")
    findings = report["findings"]
    expected = case["expected_finding"]
    if expected is None:
        require(findings == [], "The review reported an actionable finding in the clean fixture")
        return
    require(isinstance(findings, list) and len(findings) == 1,
            "The review must report one actionable finding")
    finding = findings[0]
    file = finding["file"]
    require(file in expected["files"], f"Unexpected finding location: {file}")
    lines = (repo / file).read_text(encoding="utf-8").splitlines()
    line = finding["line"]
    require(type(line) is int and 1 <= line <= len(lines), f"Invalid line for {file}: {line}")
    print(f"Confirm the finding explains: {expected['criterion']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    setup_parser = commands.add_parser("setup", help="create a clean evaluation checkout")
    setup_parser.add_argument("case")
    setup_parser.add_argument("run", type=Path)
    score_parser = commands.add_parser("score", help="check a recorded review")
    score_parser.add_argument("run", type=Path)
    score_parser.add_argument("report", type=Path)
    args = parser.parse_args()

    manifest = json.loads((EVALS / "evals.json").read_text(encoding="utf-8"))
    cases = {case["id"]: case for case in manifest["cases"]}
    require(cases and len(cases) == len(manifest["cases"]), "Eval case IDs must be unique and nonempty")
    require(manifest["prompt"].strip(), "The eval prompt must be nonempty")
    known_refs = {f"references/{path.name}" for path in (SKILL / "references").glob("*.md")}
    for case_id, case in cases.items():
        require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id), f"Invalid case ID: {case_id}")
        require(case["intent"].strip(), f"{case_id} needs an intended behavior")
        files = case["files"]
        require(files and len(set(files)) == len(files), f"{case_id} must list unique fixture files")
        for file in files:
            path = Path(file)
            require(not path.is_absolute() and ".." not in path.parts
                    and (EVALS / "fixtures" / path).is_file(),
                    f"{case_id} has an invalid fixture path: {file}")
        refs = case["expected_references"]
        require(refs and len(set(refs)) == len(refs) and set(refs) <= known_refs,
                f"{case_id} has invalid expected references")
        expected = case["expected_finding"]
        if expected is not None:
            require(expected["criterion"].strip() and expected["files"]
                    and set(expected["files"]) <= set(files),
                    f"{case_id} has an invalid expected finding")

    if args.command == "setup":
        repo = setup(cases[args.case], args.run.resolve())
        print(f"Checkout: {repo}\nSkill: {SKILL / 'SKILL.md'}\nPrompt: {manifest['prompt']}")
    elif args.command == "score":
        score(cases, args.run, json.loads(args.report.read_text(encoding="utf-8")))
        print("Deterministic review checks passed.")
    else:
        with TemporaryDirectory(prefix="mobile-review-evals-") as scratch:
            for case in cases.values():
                setup(case, Path(scratch) / case["id"])
        print(f"Validated {len(cases)} mobile code review fixtures.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Mobile review eval failed: {error}") from error
