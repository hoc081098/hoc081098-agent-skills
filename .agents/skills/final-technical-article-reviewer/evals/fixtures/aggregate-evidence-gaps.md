# Aggregate Transactions
> Estimated reading time: 4 minutes

This article explains how to choose the optimal aggregate size and how a
transaction preserves invariants under concurrent requests.

## Atomic changes

Order is an aggregate root. Each request reads TotalQuantity, evaluates its
domain rules, adds two units in memory, and persists the computed value.
Use PostgreSQL READ COMMITTED with plain SELECT and no version check.

```text
T1 BEGIN
T2 BEGIN
T1 reads 8
T2 reads 8
T1 computes 10
T2 computes 10
T1 writes 10
T1 COMMIT
T2 writes 10
T2 COMMIT
Final: 10
```

Expected total: 12. The final value of 10 necessarily violates a business
invariant. Atomicity alone makes these concurrent transactions serializable.

## Next article

The next article will discuss aggregate sizing and its trade-offs.
