# Network and Data

## Networking and Offline-First Behavior

- For fetch, cache, or sync changes, trace what the user sees when a request
  fails after cached data has rendered or the network returns mid-session.
  Check stale data, retry eligibility and backoff, and the point at which a
  successful result replaces cached state.
- For writes that may be retried, follow the local pending state through
  acknowledgement and reconciliation. Simulate a lost response after a server
  accepts a write. Check idempotency, retry bounds, and conflict handling
  against the service contract.
- For shared caches or queued operations, follow account boundaries and
  concurrent refreshes. Check that stale completions cannot overwrite a newer
  result or populate the next account's state.

## Persistence and Migration

- For schema, key, or serialization changes, start with data from a supported
  prior build. Trace migration through the next read and write, including
  defaults, indexes, and preserved user data. Exercise an upgrade from each
  previous schema path affected by the change.
- For persistence changes that introduce multiple writes, identify the
  transaction or recovery boundary. Check a failed or interrupted write,
  including storage exhaustion if the change can hit it. Verify retry and
  whether the application leaves partial data it will read later.
- Check compatibility when old and new formats can coexist across upgrades,
  rollback, or sync. Inspect how each reader handles fields or states written
  by the other side.
