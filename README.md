# hoc081098-agent-skills

Reusable playbooks for software engineering agents. Open the relevant skill
for the required context, workflow, and expected output.

## 1. Android code review

Review Android and Kotlin PRs for lifecycle safety, coroutine cancellation,
dependency direction, and test coverage. Report findings by severity with file
locations and suggested fixes. [android-code-review](.agents/skills/android-code-review/SKILL.md)

## 2. Flutter architecture

Design or refactor a Flutter feature, or review a large PR. Assess feature
boundaries, state management, dependency direction, and test strategy. Propose
a structure and incremental migration steps. [flutter-architecture](.agents/skills/flutter-architecture/SKILL.md)

## 3. iOS guidelines

Apply Swift engineering checks during PR review, implementation planning, or
release preparation. Check optional handling, UIKit and SwiftUI updates, closure
captures, lifecycle cleanup, and recovery paths. [ios-guidelines](.agents/skills/ios-guidelines/SKILL.md)

## 4. ASP.NET backend review

Review ASP.NET API and service changes for contract compatibility, authorization,
input validation, async C# usage, and data access. Report risks, recommended fixes,
and pre-merge checks. [aspnet-backend-review](.agents/skills/aspnet-backend-review/SKILL.md)

## 5. Technical article review

Review technical claims across prose, code, diagrams, and images. Use this skill
for a full publication review or a scoped technical correction. A full review
provides a verdict, supporting findings, and verification limits. [final-technical-article-reviewer](.agents/skills/final-technical-article-reviewer/SKILL.md)

## 6. Dart and Flutter package release

Audit or prepare a package release by reviewing public API changes, checking the
version and changelog, and running the publish dry run. Follow the same workflow
through publication when authorized. [release-dart-flutter-package](.agents/skills/release-dart-flutter-package/SKILL.md)
