# AGENTS.md

This repository is a personal knowledge base for reusable software engineering agent skills.

## Scope
- Store practical, concise, reusable playbooks under `.agents/skills/`.
- Focus on Android, Flutter, iOS, ASP.NET, Kotlin, C#, architecture, and code review workflows.
- Keep this repository documentation-first (no app/demo source code unless explicitly needed for a skill).

## Authoring Rules
- One skill per folder: `.agents/skills/<skill-name>/SKILL.md`.
- Use kebab-case for skill folder names.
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
1. Add or update a skill folder under `.agents/skills/`.
2. Keep changes small and focused.
3. Verify links and markdown readability.
4. Document new skill usage in `README.md`.
