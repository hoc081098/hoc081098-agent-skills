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
   - [iOS](references/ios.md) for Swift, UIKit, SwiftUI, and Apple target or host configuration.
   - [Flutter](references/flutter.md) for Dart code, Flutter state and UI, or shared
     Flutter plugin contracts.

   For a Flutter-only widget change, read the Flutter reference. For a changed
   platform channel or shared contract, also read the references for the native
   hosts whose behavior or compatibility is affected. Use callers and config
   changes as evidence of impact.
3. **Select risk checks.** Open the references whose triggers match the diff and
   apply the sections relevant to the affected behavior.
   - [Runtime and navigation](references/runtime.md) for state ownership,
     background work, route transitions, async work, or performance-sensitive paths.
   - [Network and data](references/data.md) for requests, retries, sync, caches,
     persistence, or migrations.
   - [User interface](references/ui.md) for changed layout, accessibility,
     localized content, or appearance.
   - [Platform boundaries](references/platform-boundaries.md) for permissions,
     OS or native integration, system entry points, or trust boundaries.
   - [Delivery and verification](references/delivery.md) for build or release
     settings, diagnostics, changed test coverage, or interacting failure modes.

   A behavior-preserving extraction can use the platform reference and a source
   comparison.
4. **Trace behavior.** Follow changed paths from UI events or OS callbacks
   through the repository's state, business logic, storage, and network layers
   as applicable. Check normal paths, failures, and lifecycle transitions.
   Compare the contracts the diff can affect, including upgrade compatibility.
   Evaluate dependency direction against the repository's conventions.
5. **Verify findings.** Run targeted repository checks when practical. Match
   test coverage to the changed behavior, including regressions in affected
   hosts. If checks are unavailable, state which outcome still needs evidence.
6. **Report review.** Order findings by severity. Give a file and line, the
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
