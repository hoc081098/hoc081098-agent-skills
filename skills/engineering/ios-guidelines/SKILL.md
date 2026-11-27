---
name: ios-guidelines
description: >-
  Review or plan Swift changes for iOS. Use for UIKit and SwiftUI updates,
  optional handling, memory and lifecycle management, recovery behavior,
  and release readiness.
---

# ios-guidelines

## Goal
Apply practical iOS engineering guidelines for safe, consistent, and performant Swift code changes.

## Inputs
- PR diff / changed files
- App architectural style (MVC/MVVM/Clean)
- Existing linting/testing standards

## Workflow
1. **API and model safety**
   - Use clear optional handling; avoid force unwraps unless justified.
   - Keep model transformations explicit and testable.
2. **UIKit/SwiftUI correctness**
   - Ensure UI updates occur on main thread.
   - Keep view logic thin; move business rules to testable units.
3. **Memory and lifecycle**
   - Check capture lists in closures (`[weak self]` where needed).
   - Validate observer/task cleanup on deinit/disappear.
4. **Error handling and UX fallback**
   - Handle network/storage failures with user-visible recovery paths.
   - Log meaningful diagnostics without exposing secrets.
5. **Quality gates**
   - Confirm affected tests are updated.
   - Request targeted tests for regressions in critical flows.

## Output Format
- **Compliance summary:** pass/concerns by guideline area.
- **Actionable findings:** severity + file + fix recommendation.
- **Merge recommendation:** approve / request changes with rationale.

## When to Use / Avoid
- Use for iOS PR review, implementation planning, and release readiness checks.
- Avoid for non-iOS backend-only changes.
