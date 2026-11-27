---
name: android-code-review
description: >-
  Review Android and Kotlin code changes for lifecycle safety, coroutine
  cancellation, architecture boundaries, and regression coverage. Use for
  Android pull requests and release-risk reviews involving code changes.
---

# android-code-review

## Goal
Run a focused Android PR review with attention to Kotlin quality, architecture boundaries, and app stability.

## Inputs
- PR diff / changed files
- Module map (`app`, `feature-*`, `core-*`)
- Build/test commands used by the project

## Workflow
1. **Understand change scope**
   - Identify touched layers (UI, domain, data).
   - Flag risky areas (navigation, concurrency, persistence, DI).
2. **Kotlin correctness checks**
   - Nullability correctness and safe calls.
   - Coroutine scope ownership and cancellation behavior.
   - Error handling paths and fallback behavior.
3. **Android-specific checks**
   - Lifecycle safety (Activity/Fragment/ViewModel).
   - Main-thread vs background-thread usage.
   - Resource usage (strings, dimensions, drawables) and localization impact.
4. **Architecture checks**
   - Enforce unidirectional dependencies.
   - Keep business logic outside UI controllers.
   - Validate DTO/domain mapping boundaries.
5. **Validation checks**
   - Verify existing tests cover changed behavior.
   - Request targeted tests for untested critical paths.

## Output Format
- **Summary:** 2-4 bullets on overall quality/risk.
- **Findings:** ordered by severity (High/Medium/Low), each with file + recommendation.
- **Follow-ups:** optional refactors not required for merge.

## When to Use / Avoid
- Use for Android/Kotlin code reviews and release-risk assessments.
- Avoid when changes are non-Android and no Kotlin code is involved.
