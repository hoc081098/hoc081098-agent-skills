#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Check the skill catalog and run deterministic eval checks."""

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def check_skill(path: Path) -> None:
    name = path.parent.name
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", path.read_text(), re.S)
    require(match is not None, f"{path.relative_to(ROOT)} is missing YAML frontmatter")
    metadata = yaml.safe_load(match[1])
    require(isinstance(metadata, dict), f"{name} frontmatter must be a mapping")
    require(1 <= len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) is not None,
            f"{name} must be a kebab-case skill name of at most 64 characters")
    require(metadata.get("name") == name, f"{name} frontmatter name must match its folder")
    description = metadata.get("description")
    require(isinstance(description, str) and 1 <= len(description.strip()) <= 1024,
            f"{name} must have a nonempty description of at most 1024 characters")

    ui_path = path.parent / "agents/openai.yaml"
    if ui_path.is_file():
        ui = yaml.safe_load(ui_path.read_text())
        require(isinstance(ui, dict), f"{name} Codex metadata must be a mapping")
        interface = ui.get("interface", {})
        require(isinstance(interface, dict), f"{name} Codex interface must be a mapping")
        if "short_description" in interface:
            short = interface["short_description"]
            require(isinstance(short, str) and 25 <= len(short) <= 64,
                    f"{name} short_description must be 25 to 64 characters")


def check_readme(skills: list[Path], repository: str, plugin: str, marketplace: str) -> None:
    readme = (ROOT / "README.md").read_text()
    skill_links = set()
    for link in re.findall(r"\]\(([^)\s]+)\)", readme):
        target = urlsplit(link)
        if target.scheme or target.netloc or not target.path:
            continue
        path = (ROOT / unquote(target.path)).resolve()
        require(path.exists(), f"README link target does not exist: {link}")
        if path.name == "SKILL.md":
            skill_links.add(path)
    require(skill_links == set(skills), "README skill links must match the catalog")

    commands = {
        "codex plugin marketplace add ": f"codex plugin marketplace add {repository}",
        "codex plugin add ": f"codex plugin add {plugin}@{marketplace}",
        "claude plugin install ": f"claude plugin install {plugin} --marketplace {repository}",
    }
    readme_lines = [line.strip() for line in readme.splitlines()]
    for prefix, command in commands.items():
        actual = {line for line in readme_lines if line.startswith(prefix)}
        require(actual == {command}, f"README command must match the manifest: {command}")

    skill_names = {path.parent.name for path in skills}
    for source, skill in re.findall(r"^npx skills add (\S+) --skill (\S+)$", readme, re.M):
        require(source == repository and skill in skill_names,
                f"README standalone install does not match the repository and catalog: {source} {skill}")
    for namespace, skill in re.findall(r"`/([\w-]+):([\w-]+)`", readme):
        require(namespace == plugin and skill in skill_names,
                f"README invocation does not match an installed skill: /{namespace}:{skill}")


def main() -> None:
    skills = sorted(ROOT.glob("skills/*/*/SKILL.md"))
    skill_names = {path.parent.name for path in skills}
    require(bool(skills) and len(skill_names) == len(skills), "Skill folder names must be unique")
    for skill in skills:
        check_skill(skill)

    catalog = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    root_entries = [entry for entry in catalog["plugins"] if entry["source"] == "./"]
    require([entry["name"] for entry in root_entries] == [plugin["name"]],
            "Marketplace entry for the repository root must match the plugin name")
    expected = {f"./{skill.parent.relative_to(ROOT).as_posix()}" for skill in skills}
    paths = plugin["skills"]
    require(isinstance(paths, list) and len(paths) == len(expected) and set(paths) == expected,
            "Plugin skill paths must match the skill folders on disk")
    url = urlsplit(plugin["repository"])
    repository = url.path.strip("/").removesuffix(".git")
    require(url.hostname == "github.com" and len(repository.split("/")) == 2,
            "Plugin repository must identify the GitHub owner and repo")
    check_readme(skills, repository, plugin["name"], catalog["name"])
    print(f"Checked catalog and README for {len(skills)} skills.", flush=True)

    for validator in sorted(ROOT.glob("skills/*/*/scripts/validate_evals.py")):
        subprocess.run([sys.executable, validator], cwd=ROOT, check=True)
    for release_eval in sorted(ROOT.glob("skills/*/*/evals/release_eval.py")):
        subprocess.run([sys.executable, release_eval, "self-test"], cwd=ROOT, check=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError,
            subprocess.CalledProcessError) as error:
        sys.exit(f"Skill check failed: {error}")
