---
title: A Per-Process Token Bucket for API Rate Limiting
description: A conceptual token-bucket limiter for one application process.
readingTime: 4 minutes
---

# A Per-Process Token Bucket for API Rate Limiting

This example limits requests inside one application process. It does not claim
to enforce a global limit across replicas.

The bucket starts with `capacity` tokens and records the current monotonic time
as `lastRefill`. Tokens refill according to elapsed monotonic time. A request
consumes one token when available; otherwise it is rejected. Synchronization
around the entire state transition prevents two threads from spending the same
token or applying timestamps out of order.

```text
tryAcquire():
  with bucket locked:
    now = monotonicNow()
    elapsed = now - lastRefill
    tokens = min(capacity, tokens + elapsed * refillRate)
    lastRefill = now

    if tokens < 1:
      return false

    tokens = tokens - 1
    return true
```

The dashboard below is supplementary evidence from a private load-test system;
its pixels are not available in this review workspace.

![Private load-test dashboard](./private-rate-limit-dashboard.png)

The limiter may reset when the process restarts. Applications that require one
shared limit across replicas need coordinated state or a dedicated rate-limit
service, which is outside this article's scope.

## Conclusion

For a single process, a synchronized token bucket provides explicit burst
capacity and a steady refill rate. The design makes no distributed consistency
guarantee.
