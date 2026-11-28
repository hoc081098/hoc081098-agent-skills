---
name: mobile-code-review
description: >-
  Review Android/Kotlin, iOS/Swift, and Flutter/Dart code changes for
  correctness, lifecycle safety, architecture boundaries, and regressions.
  Use for mobile pull requests, local diffs, and changes to shared or native
  host contracts.
---

# Mobile Code Review

## Goal

Identify actionable problems in a mobile change and give the author enough
evidence to reproduce or fix each one.

## Inputs

- The PR, diff, or worktree scope and its baseline. Include relevant new files
  when reviewing local changes.
- Intended behavior, acceptance criteria, or regression report when available.
- Repository guidance, existing architecture, and project-owned verification
  commands.

## Workflow

1. **Establish scope.** Inspect the diff, surrounding code, affected callers,
   and relevant tests. Check what behavior the user or PR intends and distinguish
   a regression from an intentional change. Report material uncertainty about
   the baseline or expected behavior.
2. **Identify affected platforms.** Trace changed behavior and contracts into
   their consumers. Load only the applicable platform references.
   - [Android](references/android.md) for Android app, library, or maintained host changes.
   - [iOS](references/ios.md) for Swift, UIKit, SwiftUI, or maintained iOS host changes.
   - [Flutter](references/flutter.md) for Dart code, Flutter state and UI, or shared
     Flutter plugin contracts.

   For a Flutter-only widget change, read the Flutter reference. For a changed
   platform channel or shared contract, also read the references for the native
   hosts whose behavior or compatibility is affected. Use callers and config
   changes as evidence of impact.
3. **Trace behavior.** Check normal paths, failures, and lifecycle transitions.
   Follow state and side effects across layer boundaries. Compare public or
   shared contracts, persistence, and backward compatibility when the diff
   changes them. Evaluate dependency direction against the repository's
   conventions and the behavior the change must preserve.
4. **Verify findings.** Run targeted repository checks when practical. Match
   test coverage to the changed behavior, including regressions in affected
   hosts. If checks are unavailable, state which outcome still needs evidence.
5. **Report review.** Order findings by severity. Give a file and line, the
   condition that triggers the issue, the impact, and a concrete fix or check.
   Mark optional improvements separately. Apply fixes when the user requests
   them.

## Output

- Findings with severity, location, and evidence.
- Checks run, their results, and material validation gaps.
- A concise merge recommendation for a PR, tied to the findings and evidence.
  State the result directly when there are no actionable findings.

## Adaptation

Use the smallest review scope that covers the affected behavior. For a release
risk question, review the specified diff and report compatibility or evidence
gaps. Use the project's planning and release workflows for those tasks.
