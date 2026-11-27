# hoc081098-agent-skills

Reusable agent skills for engineering, package releases, and technical writing.

## Install

### Codex

Run these installation commands in a terminal.

```sh
codex plugin marketplace add hoc081098/hoc081098-agent-skills
codex plugin add hoc081098-skills@hoc081098
```

Codex and Claude Code share the same marketplace catalog. `owner/repo` points to
its GitHub source. The install ID `plugin@marketplace` combines the plugin entry's
`name` in `plugins` with the catalog's top-level `name`.
[Marketplace manifest](.claude-plugin/marketplace.json)

- **Codex CLI** — Run `codex` in your project directory. Type `$` or enter
  `/skills` in the Codex prompt to open the skill picker.
- **Codex in the desktop app** — Open a Codex chat for your project and type
  `$` in the message box to open the skill picker.

To try a skill, select **Android Code Review** (`android-code-review`) and ask
Codex to review the current Android diff for lifecycle and coroutine issues.

### Claude Code

```sh
claude plugin install hoc081098-skills --marketplace hoc081098/hoc081098-agent-skills
```

Start a new Claude Code session and invoke a skill by its plugin-qualified name,
for example `/hoc081098-skills:android-code-review`.

### Individual skills

Select a skill and target agent for the current project. [skills CLI](https://skills.sh)

```sh
npx skills add hoc081098/hoc081098-agent-skills --skill android-code-review
```

## Skills

### Engineering

1. **Android code review**

   Review Android and Kotlin PRs for lifecycle safety, coroutine cancellation,
   dependency direction, and test coverage. Report findings by severity with file
   locations and suggested fixes. [android-code-review](skills/engineering/android-code-review/SKILL.md)

2. **Flutter architecture**

   Design or refactor a Flutter feature, or review a large PR. Assess feature
   boundaries, state management, dependency direction, and test strategy. Propose
   a structure and incremental migration steps. [flutter-architecture](skills/engineering/flutter-architecture/SKILL.md)

3. **iOS guidelines**

   Apply Swift engineering checks during PR review, implementation planning, or
   release preparation. Check optional handling, UIKit and SwiftUI updates, closure
   captures, lifecycle cleanup, and recovery paths. [ios-guidelines](skills/engineering/ios-guidelines/SKILL.md)

4. **ASP.NET backend review**

   Review ASP.NET API and service changes for contract compatibility, authorization,
   input validation, async C# usage, and data access. Report risks, recommended fixes,
   and pre-merge checks. [aspnet-backend-review](skills/engineering/aspnet-backend-review/SKILL.md)

### Releases

5. **Dart and Flutter package release**

   Audit or prepare a package release by reviewing public API changes, checking the
   version and changelog, and running the publish dry run. Follow the same workflow
   through publication when authorized. [release-dart-flutter-package](skills/releases/release-dart-flutter-package/SKILL.md)
   · [Release evaluations](skills/releases/release-dart-flutter-package/evals/README.md)

### Technical writing

6. **Technical article review**

   Review technical claims across prose, code, diagrams, and images. Use this skill
   for a full publication review or a scoped technical correction. A full review
   provides a verdict, supporting findings, and verification limits. [final-technical-article-reviewer](skills/technical-writing/final-technical-article-reviewer/SKILL.md)

## License

[MIT](LICENSE)
