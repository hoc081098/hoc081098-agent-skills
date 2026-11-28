# iOS Review

- **Swift contracts** — Trace optional values through callers and verify
  force unwraps at reachable inputs. Check model transformations, failure paths,
  and API availability against the supported deployment targets when relevant.
- **UIKit and SwiftUI** — Check UI updates and shared view state for correct
  main-thread or actor isolation. Verify where state is owned and how it
  behaves across view updates, navigation, or identity changes.
- **Lifetime and work** — Trace closure captures to the objects that own
  callbacks. Check cleanup of tasks, subscriptions, and observers when their
  owner is released or the relevant view disappears.
- **Capabilities and delivery** — Follow the affected target's effective
  `Info.plist` and `CODE_SIGN_ENTITLEMENTS`. Check associated domains for
  universal links and the receiving app or scene path for cold and warm launches.
  For background tasks, trace registration and expiration handling.
- **Boundaries and recovery** — Check business logic placement against the
  project's architecture. Verify network and storage recovery paths and how
  sensitive data is treated in diagnostics.
- **Proof** — Use the repository's supported target, scheme, and tests.
  Include the affected configuration. Identify any device, simulator, or
  platform behavior still needing evidence.
