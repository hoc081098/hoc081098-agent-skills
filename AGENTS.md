# AGENTS.md

This repository is a personal knowledge base for reusable software engineering agent skills.

## Scope
- Store practical, concise, reusable playbooks under `skills/<category>/`.
- Focus on Android, Flutter, iOS, ASP.NET, Kotlin, C#, architecture, and code review workflows.
- Keep this repository documentation-first (no app/demo source code unless explicitly needed for a skill).

## Authoring Rules
- Give each skill its own `skills/<category>/<skill-name>/` folder with a `SKILL.md` file.
- Use kebab-case for skill folder names.
- Add YAML frontmatter with a `name` matching the folder name and a `description` that explains when the skill applies.
- Keep a skill's supporting files inside its folder so they are available after installation.
- Keep instructions framework-agnostic where possible; include stack-specific checks when needed.
- Prefer checklists and short decision trees over long prose.
- Include:
  - Goal
  - Inputs / context needed
  - Step-by-step workflow
  - Output expectations
  - Adaptation notes (when to use / when not to use)

## Quality Bar
- Instructions must be executable by an agent without hidden assumptions.
- Favor deterministic checks (commands, file paths, validation criteria).
- Avoid tool lock-in unless required by the stack.
- Update `README.md` when adding or reorganizing skills.

## Contribution Pattern
1. Add or update a skill in the relevant category under `skills/`.
2. Keep changes small and focused.
3. Update the skill path in `.claude-plugin/plugin.json` and `README.md` when adding or moving a skill.
4. Run `uv run --script scripts/check_skills.py` to check the catalog, README links, and eval fixtures. Review Markdown readability before submitting.
