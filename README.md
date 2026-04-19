# hoc081098-agent-skills

A personal knowledge base of reusable agent skills for software engineering workflows.

This repository is intentionally **instruction/playbook-focused**. It does not contain demo apps or product code.

## Purpose

Use this repo to store concise, practical skills that agents can repeatedly apply across projects, especially for:
- Android (Kotlin)
- Flutter
- iOS
- ASP.NET (C#)
- Architecture reviews
- Code review workflows

## Repository Structure

```text
.agents/
  skills/
    android-code-review/
      SKILL.md
    flutter-architecture/
      SKILL.md
    ios-guidelines/
      SKILL.md
    aspnet-backend-review/
      SKILL.md
AGENTS.md
README.md
```

## How to Use

1. Pick a skill folder from `.agents/skills/`.
2. Read `SKILL.md` and gather the required inputs/context.
3. Execute the checklist/workflow in order.
4. Produce outputs in the format described by the skill.
5. Adapt using the “when to use / when not to use” notes.

## Expanding the Knowledge Base

When adding a new skill:
- Create `.agents/skills/<skill-name>/SKILL.md`.
- Keep instructions concise and reusable.
- Prefer checklists, validation criteria, and clear deliverables.
- Update this README if structure or usage guidance changes.
