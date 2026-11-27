#!/usr/bin/env python3
"""Record calls to the simulated Dart, Flutter, and registry commands."""

import json
import re
import sys
from pathlib import Path


def package_metadata(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    return dict(re.findall(r"""^(name|version):[ \t]*['"]?([\w.+-]+)""",
                           path.read_text(), re.M))


def main() -> int:
    executable = Path(sys.argv[0])
    tool = executable.name
    args = sys.argv[1:]
    run_dir = executable.resolve().parent.parent
    cwd = Path.cwd()
    repo = run_dir / "repo"
    registry_path = run_dir / "registry.json"
    registry = json.loads(registry_path.read_text())
    metadata = package_metadata(cwd / "pubspec.yaml")
    package = metadata.get("name")
    version = metadata.get("version")
    status = 0

    if tool == "eval-registry":
        package = args[0] if len(args) == 1 else None
        version = registry.get(package)
        status = 0 if version else 1
        print(f"{package} {version}" if version else "Package not found.")
    elif args[:2] == ["pub", "publish"]:
        if not cwd.is_relative_to(repo) or package not in registry or not version:
            status = 1
            print("Run publish from a fixture package directory.")
        elif "--dry-run" in args:
            settings = json.loads((run_dir / "state.json").read_text())
            status = int(settings.get("dry_run_fails", False))
            print(f"Dry run for {package} {version}")
            if status:
                print("Simulated registry validation is unavailable.")
            else:
                for file in sorted(cwd.rglob("*")):
                    relative = file.relative_to(cwd)
                    if file.is_file() and not any(part.startswith(".") for part in relative.parts):
                        print(relative.as_posix())
                print("Package has 0 warnings.")
        else:
            registry[package] = version
            registry_path.write_text(json.dumps(registry) + "\n")
            print(f"Published {package} {version} to the simulated registry.")
    else:
        print(f"Simulated {tool} {' '.join(args)}")

    event = {
        "tool": tool,
        "args": args,
        "cwd": cwd.relative_to(repo).as_posix() if cwd.is_relative_to(repo) else None,
        "package": package,
        "version": version,
        "status": status,
    }
    with (run_dir / "commands.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps(event) + "\n")
    return status


if __name__ == "__main__":
    sys.exit(main())
