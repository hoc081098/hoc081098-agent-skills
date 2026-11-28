# Android Review

- **Lifecycle and state** — Verify ownership across Activity, Fragment, and
  ViewModel lifecycles. Check UI updates and collection against the lifetime of
  the screen, including recreation and navigation away.
- **Coroutines and threads** — Trace the scope that starts asynchronous work.
  Check cancellation, exception handling, and fallback behavior. Look for
  blocking I/O on the main thread and stale results applied after disposal.
- **Kotlin contracts** — Check nullable inputs, platform types, data mapping,
  and error paths at real callers. Trace navigation arguments, permissions,
  manifest entries, and persisted data where the diff changes them.
- **Dependencies and resources** — Follow the repository's module and layer
  direction. Check ownership of business rules and DTO/domain mapping. Verify
  changed strings, dimensions, and drawables against resource and localization
  conventions.
- **Proof** — Use the repository's targeted Gradle checks. Relate each test to
  the affected lifecycle path, build variant, or shared contract.
