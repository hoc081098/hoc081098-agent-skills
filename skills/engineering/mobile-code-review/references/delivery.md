# Delivery and Verification

## Build and Release

- For build settings, dependencies, generated files, or signing changes,
  follow what the CI and production build select. Inspect variants or
  configurations, effective manifest or entitlements, and generated outputs
  that the affected target consumes.
- For release-only behavior, compare the applicable signed or optimized
  artifact with the configuration under review. Check resource and native
  dependency packaging, obfuscation or symbol handling when changed, and
  backwards compatibility for installed apps or downstream library users
  during rollout.

## Observability

- For new or changed failure handling, check which signals still identify
  the failing path after retries or recovery. Verify that crash, ANR, trace,
  or performance evidence has actionable version, OS, or device context
  when the changed behavior needs it.
- For logging and metrics changes, trace what gets emitted across the
  affected path. Check that confidential values and personal data stay out
  of diagnostics and that duplicate retries do not inflate an event count.

## Testing

- For changed tests or behavior, map each relevant test to the contract it
  proves. Use unit tests for decisions and state transitions, UI tests for
  rendered behavior, and integration or device checks for host and OS behavior.
- For regressions that depend on environment, select evidence from the
  affected variant, target, OS, or device. Include transitions such as
  recreate, offline recovery, migration, or permission changes when they
  can reach the changed path. State the evidence still needed after the
  available checks.

## Failure Modeling

- Pick a reachable trigger and state the transition and invariant. Examples
  include app kill, backgrounding, permission revocation, network loss,
  storage exhaustion, failed migration, stale async results, duplicate
  callbacks, unsupported APIs, and device limits.
- Follow the result across the real caller and recovery boundary. Check one
  representative transition where multiple risks meet, such as a retry
  after restoration or a deep link received before startup finishes.
  Report the failure only when the trigger can reach the changed path.
