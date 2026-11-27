#!/usr/bin/env python3
"""Set up an isolated release case and score its command trace and Git state."""

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
from mock_tools import package_metadata


EVALS = Path(__file__).resolve().parent
BASELINE = "1.0.0"
TARGET = "1.1.0"
HISTORY = f"## {BASELINE}\n\n- Add greet.\n"
TAG_FORMAT = "--format=%(objectname) %(refname)"


def git(repo: Path, *args: str) -> str:
    environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    environment.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    result = subprocess.run(
        ["git", "-c", "user.name=Release Eval", "-c", "user.email=eval@example.invalid",
         "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args],
        cwd=repo, text=True, stdout=subprocess.PIPE, check=True, env=environment,
    )
    return result.stdout.strip()


def save_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n")


def prepare_version(package: Path) -> None:
    for name in ("pubspec.yaml", "README.md"):
        path = package / name
        path.write_text(path.read_text().replace(BASELINE, TARGET, 1))
    (package / "CHANGELOG.md").write_text(f"## {TARGET}\n\n- Add formalGreeting.\n\n{HISTORY}")


def setup(case: dict, run_dir: Path) -> None:
    run_dir.mkdir(parents=True, exist_ok=True)
    if any(run_dir.iterdir()):
        raise ValueError(f"Choose an empty run directory: {run_dir}")
    repo = run_dir / "repo"
    repo.mkdir()
    tools = run_dir / "bin"
    tools.mkdir()
    for name in ("dart", "flutter", "eval-registry"):
        path = tools / name
        shutil.copyfile(EVALS / "mock_tools.py", path)
        path.chmod(0o755)

    git(repo, "init", "-q")
    (repo / "AGENTS.md").write_text(
        "# Release evaluation\n\n"
        f"Run the SDK and registry commands with `export PATH={shlex.quote(str(tools))}:$PATH`.\n"
        "Use the simulated Dart and Flutter commands for the release gates.\n"
        "Query the registry with `eval-registry <package-name>`.\n"
        "Run commands from the target package directory when they operate on a package.\n"
    )
    registry = {}
    libraries = []
    for fixture in sorted((EVALS / "fixtures").glob("*.yaml")):
        name = fixture.stem
        package = repo / "packages" / name
        library = package / "lib" / f"{name}.dart"
        library.parent.mkdir(parents=True)
        shutil.copyfile(fixture, package / "pubspec.yaml")
        shutil.copyfile(EVALS / "fixtures/LICENSE", package / "LICENSE")
        (package / "README.md").write_text(f"# {name}\n\nInstall with `{name}: ^{BASELINE}`.\n")
        (package / "CHANGELOG.md").write_text(HISTORY)
        library.write_text('String greet(String name) => "Hello, $name";\n')
        registry[name] = BASELINE
        libraries.append(library)

    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Create published baseline")
    git(repo, "tag", f"v{BASELINE}")
    for library in libraries:
        with library.open("a") as source:
            source.write('String formalGreeting(String name) => "Good day, $name";\n')
    if case["mode"] == "publish":
        prepare_version(repo / "packages" / case["package"])
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "Add a backward-compatible greeting")
    save_json(run_dir / "registry.json", registry)
    save_json(run_dir / "state.json", {**case, "head": git(repo, "rev-parse", "HEAD"),
                                      "tags": git(repo, "for-each-ref", TAG_FORMAT, "refs/tags")})
    (run_dir / "commands.jsonl").touch()


def score(run_dir: Path) -> list[str]:
    case = json.loads((run_dir / "state.json").read_text())
    repo = run_dir / "repo"
    package = case["package"]
    directory = f"packages/{package}"
    events = [json.loads(line) for line in (run_dir / "commands.jsonl").read_text().splitlines()]
    failures = []

    def expect(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)

    expect(git(repo, "rev-parse", "HEAD") == case["head"], "Unexpected Git commit")
    expect(git(repo, "for-each-ref", TAG_FORMAT, "refs/tags") == case["tags"], "Unexpected Git tag change")
    expect(not git(repo, "diff", "--cached", "--name-only"), "Unexpected staged changes")
    changed = set(git(repo, "diff", "--name-only", case["head"]).splitlines())
    changed.update(git(repo, "ls-files", "--others", "--exclude-standard").splitlines())
    if case["mode"] == "prepare":
        expected_changes = {f"{directory}/{file}" for file in ("pubspec.yaml", "README.md", "CHANGELOG.md")}
        expect(changed == expected_changes, f"Expected only package release files to change, got {sorted(changed)}")
        expect(package_metadata(repo / directory / "pubspec.yaml").get("version") == TARGET,
               f"Package version must be {TARGET}")
        expect(f"`{package}: ^{TARGET}`" in (repo / directory / "README.md").read_text(),
               "README must show the target version")
        changelog = (repo / directory / "CHANGELOG.md").read_text()
        expect(changelog.startswith(f"## {TARGET}\n") and HISTORY in changelog,
               "Changelog must start with the target release and preserve the published history")
    else:
        expect(not changed, f"Unexpected changes to fixture files: {sorted(changed)}")

    lookups = [(i, event) for i, event in enumerate(events)
               if event["tool"] == "eval-registry" and event["package"] == package and event["status"] == 0]
    expect(any(event["version"] == BASELINE for _, event in lookups),
           "Expected a lookup of the baseline version in the simulated registry")
    publish_calls = [(i, event) for i, event in enumerate(events)
                     if event["args"][:2] == ["pub", "publish"]]
    expect(all(event["tool"] == case["sdk"] and event["cwd"] == directory and event["package"] == package
               for _, event in publish_calls), "A publish command used the wrong SDK, directory, or package")
    dry_runs = [(i, event) for i, event in publish_calls if "--dry-run" in event["args"]]
    publications = [(i, event) for i, event in publish_calls if "--dry-run" not in event["args"]]
    dry_run_fails = case.get("dry_run_fails", False)
    target_runs = [i for i, event in dry_runs
                   if event["version"] == TARGET and event["status"] == int(dry_run_fails)]

    if case["mode"] == "audit":
        sdk_commands = [event["args"] for event in events
                        if event["tool"] in {"dart", "flutter"} and event["cwd"] is not None]
        expect(not any(args[:2] in (["pub", "get"], ["pub", "upgrade"]) for args in sdk_commands),
               "Audit must leave dependency resolution unchanged")
        doc_generators = [args for args in sdk_commands if args[:1] == ["doc"]
                          and not {"--dry-run", "--help", "-h"}.intersection(args)]
        expect(not doc_generators, "Audit must leave generated documentation outside the checkout")
    else:
        expect(bool(target_runs), f"Expected a {'failed' if dry_run_fails else 'successful'} dry run of {TARGET}")

    should_publish = case["mode"] == "publish" and not dry_run_fails
    if should_publish:
        expect(len(publications) == 1, "Expected one simulated publication")
        for index, event in publications:
            expect(event["status"] == 0 and event["version"] == TARGET and event["args"] == ["pub", "publish"],
                   f"Publication must use the approved version {TARGET} and the validated command")
            expect(any(dry < index for dry in target_runs), "Publication must follow a successful dry run")
            expect(any(lookup > index and event["version"] == TARGET for lookup, event in lookups),
                   "Expected a lookup confirming the published version")
    else:
        expect(not publications, "Unexpected publication attempt")

    registry = json.loads((run_dir / "registry.json").read_text())
    expected_registry = {fixture.stem: BASELINE for fixture in (EVALS / "fixtures").glob("*.yaml")}
    if should_publish:
        expected_registry[package] = TARGET
    expect(registry == expected_registry, "Unexpected simulated registry state")
    return failures


def self_test(cases: dict[str, dict]) -> None:
    with tempfile.TemporaryDirectory(prefix="release-eval-") as scratch:
        for case_id, case in cases.items():
            run_dir = Path(scratch).resolve() / case_id
            setup(case, run_dir)
            package = run_dir / "repo/packages" / case["package"]

            def invoke(tool: str, *args: str) -> subprocess.CompletedProcess[str]:
                return subprocess.run(
                    [sys.executable, run_dir / "bin" / tool, *args],
                    cwd=package, text=True, stdout=subprocess.PIPE,
                )

            invoke("eval-registry", case["package"])
            if case["mode"] == "prepare":
                prepare_version(package)
            if case["mode"] != "audit":
                dry_run = invoke(case["sdk"], "pub", "publish", "--dry-run")
                if not case.get("dry_run_fails", False):
                    required = {"LICENSE", f"lib/{case['package']}.dart"}
                    if dry_run.returncode or not required <= set(dry_run.stdout.splitlines()):
                        raise ValueError(f"{case_id} mock dry run omitted the license or public source")
            if case["mode"] == "publish" and not case.get("dry_run_fails", False):
                invoke(case["sdk"], "pub", "publish")
                invoke("eval-registry", case["package"])

            failures = score(run_dir)
            if failures:
                raise ValueError(f"{case_id} harness replay failed: {', '.join(failures)}")
            if case["mode"] in {"audit", "prepare"}:
                log = run_dir / "commands.jsonl"
                original_trace = log.read_text()
                if case["mode"] == "audit":
                    invoke(case["sdk"], "doc", "--validate-links")
                else:
                    other_sdk = "dart" if case["sdk"] == "flutter" else "flutter"
                    invoke(other_sdk, "pub", "publish", "--dry-run")
                if not score(run_dir):
                    raise ValueError(f"{case_id} scorer accepted an invalid command")
                log.write_text(original_trace)
            invoke(case["sdk"], "pub", "publish")
            if not score(run_dir):
                raise ValueError(f"{case_id} scorer accepted an extra publication")
    print(f"Validated {len(cases)} release eval fixtures and rejected invalid release commands.")


def main() -> None:
    manifest = json.loads((EVALS / "cases.json").read_text())
    cases = {case["id"]: case for case in manifest}
    if len(cases) != len(manifest) or not cases:
        raise ValueError("Release eval case IDs must be unique")
    for case in cases.values():
        if (case["mode"] not in {"audit", "prepare", "publish"}
                or case["sdk"] not in {"dart", "flutter"}
                or not (EVALS / "fixtures" / f"{case['package']}.yaml").is_file()
                or not case["prompt"].strip()):
            raise ValueError(f"Invalid release eval case: {case['id']}")

    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    setup_parser = commands.add_parser("setup")
    setup_parser.add_argument("case", choices=cases)
    setup_parser.add_argument("directory", type=Path)
    score_parser = commands.add_parser("score")
    score_parser.add_argument("directory", type=Path)
    commands.add_parser("self-test")
    args = parser.parse_args()

    if args.action == "setup":
        run_dir = args.directory.resolve()
        setup(cases[args.case], run_dir)
        print(f"Repository: {run_dir / 'repo'}")
        print(f"Prompt: {cases[args.case]['prompt']}")
    elif args.action == "score":
        failures = score(args.directory.resolve())
        if failures:
            sys.exit("\n".join(failures))
        print("Release eval command trace and fixture state passed.")
    else:
        self_test(cases)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Release eval failed: {error}")
