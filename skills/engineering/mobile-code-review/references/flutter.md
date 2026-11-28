# Flutter Review

- **State and side effects** — Trace the owner of state, subscriptions, and
  asynchronous work. Check disposal, rebuilds, and delayed results after
  navigation. Verify that loading, success, and failure follow the intended
  transitions and that rebuilds preserve side-effect semantics.
- **Feature boundaries** — Check presentation, state, domain, and data
  responsibilities against the project's conventions. Trace dependencies and
  mapping to the affected callers. Inspect changes to adapters for platform
  or service code.
- **Host contracts** — When a plugin, channel, or FFI boundary changes, trace
  arguments, results, and errors through the maintained native implementations.
  Check platform parity where the contract promises it.
- **Proof** — Use the repository's targeted Dart or Flutter checks. Match unit
  tests to state transitions and domain logic, widget tests to rendering and
  interaction, and integration checks to affected end-to-end flows.
