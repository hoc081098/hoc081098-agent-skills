# Runtime and Navigation

## Lifecycle and State

- When state ownership changes, walk the screen through recreation, background
  and foreground, and process restoration. Check which values must survive
  each transition and where they are restored. Use a populated form or
  navigation stack to expose loss and duplicate initialization.
- When subscription or resource ownership changes, trace creation and teardown
  to the same lifetime. Leave and reopen the screen and check that exactly
  one active owner receives updates.

## Background Execution

- For scheduled work, trace eligibility, cancellation, and restart to the
  platform scheduler. Check what happens if the OS stops work between a
  remote side effect and a local completion record.
- For retry or resume changes, inspect persisted progress and deduplication.
  Test interruption and restart around the commit boundary. Include background
  restrictions or battery constraints when the feature depends on them.

## Navigation

- For route, back stack, or external entry changes, compare the destination,
  arguments, and resulting back stack for cold start, warm start, and
  restoration. Check deep links with missing arguments and any authentication
  redirect that must preserve the intended destination.
- For a picker, browser, or other external round trip, trace cancel and
  return through the current route. Check what happens if the app is
  recreated before the result arrives.

## Concurrency

- For changed asynchronous work, follow the owner, thread or actor,
  cancellation, and final state write. Delay the first of two requests
  so it completes last and check which result reaches the UI or store.
- For callbacks, retries, and shared state, find the boundary that serializes
  updates or deduplicates results. Check cancellation during a write and
  two deliveries of the same event where the path permits them.

## Performance, Memory, and Battery

- For work moved onto a frame, scroll, or input path, identify newly repeated
  I/O, parsing, layout, or image decoding. Use representative data and the
  repository's profiling tools to measure frame time or input latency.
- For long-lived resources, polling, location, or timers, trace their runtime
  cost and shutdown path. Check that leaving the feature releases retained
  objects and ends work whose purpose has finished. For sustained workloads,
  check battery use or thermal throttling when they affect the feature.
