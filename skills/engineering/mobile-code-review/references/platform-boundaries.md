# Platform Boundaries

## Permissions and Privacy

- When the diff requests or uses a capability, trace the declared permission
  or entitlement, the runtime state check, and the denied, revoked, or limited
  path. Verify the same feature after settings change while the app is away.
- For newly accessed or collected data, follow its purpose, retention, and
  destination. Check the platform declarations and permission explanation
  against what the affected build actually requests or sends.

## Platform-Specific Behavior

- For an API, OS-specific branch, or device capability change, check
  availability against the repository's supported versions and targets.
  Exercise the fallback and check its user-visible contract.
- Trace configuration and platform conventions through the effective
  Android variant, Apple target, or Flutter host. Check each supported path
  that actually consumes the changed configuration.

## Flutter–Native Integration

- For a plugin, channel, or FFI change, trace registration, method or symbol,
  argument and result shapes, errors, and thread or isolate ownership into
  each maintained consumer affected by the diff. Check calls made before
  registration or after engine or host teardown where reachable.
- For changed callbacks or streams, trace subscriptions, cancellation, and
  who completes the Dart request. Check success, unavailable capability, and
  native error paths on the affected host.

## System Integrations

- For notifications, camera or location, sharing and pickers, sensors, or
  biometrics, trace the system result into the receiving app state. Exercise
  relevant cancellation, stale or duplicate delivery, and unsupported devices.
- For system launch or links, verify the effective declaration and receiver
  for the affected build. Check delivery while the app is closed and while
  it is already open, then check the destination or resulting action.

## Security

- When the diff adds an entry point or trust boundary, identify the source
  of input, who can invoke the action, and where identity, authorization, and
  input validation are enforced. Follow the data to the protected operation.
- For secrets or personal data, trace storage, transport, caches, logs, and
  cleanup when the user signs out or data is removed. Verify that the changed
  app uses the repository's approved storage and transport controls.
