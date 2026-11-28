# Flutter Review

- **State and side effects** — Trace the owner of state, subscriptions, and
  asynchronous work. Check disposal, rebuilds, and delayed results after
  navigation. Verify that loading, success, and failure follow the intended
  transitions and that rebuilds preserve side-effect semantics. After an async
  gap, trace whether the context or state is still valid where it is used.
- **Feature boundaries** — Check presentation, state, domain, and data
  responsibilities against the project's conventions. Trace dependencies and
  mapping to the affected callers. Inspect changes to adapters for platform
  or service code.
- **Host contracts** — When a plugin, channel, or FFI boundary changes, trace
  the affected host declarations and implementations. For registration
  changes, trace `pubspec.yaml` and the relevant native registrant or host setup.
  Check platform parity where the contract promises it.
- **Generated code** — For changes to models or annotated APIs, check
  generated serialization or bindings and the affected callers. Use the
  repository's generation workflow to establish whether outputs match inputs.
- **Proof** — Use the repository's targeted Dart or Flutter checks. Match unit
  tests to state transitions and domain logic, widget tests to rendering and
  interaction, and integration checks to affected end-to-end flows.
