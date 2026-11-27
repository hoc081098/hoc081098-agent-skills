---
name: flutter-architecture
description: >-
  Design, refactor, or review Flutter feature architecture. Use for feature
  boundaries, state management, dependency direction, testing strategy, and
  incremental migrations.
---

# flutter-architecture

## Goal
Assess and improve Flutter architecture decisions for maintainability, testability, and delivery speed.

## Inputs
- Feature requirements or PR diff
- Current state management approach (Bloc/Riverpod/Provider/etc.)
- Directory/module layout

## Workflow
1. **Map feature boundaries**
   - Define presentation, application/state, domain, and data responsibilities.
2. **State management fit check**
   - Confirm chosen pattern matches feature complexity.
   - Ensure side effects are isolated from widgets.
3. **Dependency direction**
   - UI depends on abstractions/use cases, not concrete data sources.
   - Keep platform/service integration behind adapters.
4. **Scalability review**
   - Evaluate reusability of shared widgets and domain logic.
   - Identify coupling that blocks parallel team work.
5. **Testing strategy alignment**
   - Widget tests for UI behavior.
   - Unit tests for state logic/use cases.
   - Integration tests only for critical end-to-end flows.

## Output Format
- **Architecture snapshot:** current pattern and main trade-offs.
- **Recommended structure:** concrete folder/module changes.
- **Migration steps:** incremental, low-risk sequence.

## When to Use / Avoid
- Use when designing/refactoring Flutter features or reviewing large PRs.
- Avoid for tiny UI-only changes with no architectural impact.
