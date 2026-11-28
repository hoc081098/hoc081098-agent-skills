# Android Review

- **Lifecycle and state** — Verify ownership across Activity, Fragment, and
  ViewModel lifecycles. Check UI updates and collection against the lifetime of
  the screen, including recreation and navigation away.
- **Compose** — Check effect keys against the values they capture. Trace
  state that must survive rotation or process restoration into the screen's
  saved-state path. Check stable row identity when a list can reorder.
- **Coroutines and threads** — Trace the scope that starts asynchronous work.
  Check cancellation, exception handling, and fallback behavior. Look for
  blocking I/O on the main thread and stale results applied after disposal.
- **Scheduled work** — For WorkManager changes, verify constraints and unique
  work keys against the operations they protect. Check deferred execution
  under background restrictions if the feature promises timely results.
- **Kotlin contracts** — Check nullable inputs, platform types, data mapping,
  and error paths at real callers. Trace navigation arguments, permissions,
  manifest entries, and persisted data where the diff changes them.
- **Dependencies and resources** — Follow the repository's module and layer
  direction. Check ownership of business rules and DTO/domain mapping. Verify
  changed strings, dimensions, and drawables against resource and localization
  conventions.
- **Proof** — Use the repository's targeted Gradle checks. Relate each test to
  the affected lifecycle path, build variant, or shared contract. Check the
  merged manifest and API availability for the affected variant when source
  sets or manifest entries change.
