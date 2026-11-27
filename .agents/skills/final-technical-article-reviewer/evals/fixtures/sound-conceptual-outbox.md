---
title: Reliable Order Notifications with a Transactional Outbox
description: A conceptual flow from an in-process Domain Event to an Integration Event.
readingTime: 6 minutes
---

# Reliable Order Notifications with a Transactional Outbox

This article explains the solution design, not a production-ready framework.
It assumes one relational database stores both the order and its outbox row in
the same local transaction.

When an order is confirmed, the aggregate records an `OrderConfirmed` Domain
Event. The application dispatches that event to an in-process handler before
commit. The handler maps it to an `OrderConfirmedIntegrationEvent` and adds a
serialized outbox row to the same Unit of Work. Saving and committing persist
the order and outbox row atomically.

```csharp
await using var transaction = await db.Database.BeginTransactionAsync(ct);

order.Confirm();
db.Orders.Update(order);

// In-process handlers may add tracked outbox rows; they do not call the broker.
await domainEvents.DispatchAsync(order.DequeueDomainEvents(), ct);

await db.SaveChangesAsync(ct);
await transaction.CommitAsync(ct);
```

Only committed outbox rows are visible to the relay. In a separate background
loop, the relay publishes the Integration Event to the broker and then marks
the row processed.

```mermaid
sequenceDiagram
    participant API as Order API
    participant Handler as In-process Domain Handler
    participant DB as Order Database + Outbox
    participant Relay as Outbox Relay
    participant Broker as Message Broker

    API->>Handler: Dispatch OrderConfirmed domain event
    Handler->>DB: Add integration event to pending Unit of Work
    API->>DB: Commit order + outbox
    Relay->>DB: Read committed outbox row
    Relay->>Broker: Publish OrderConfirmedIntegrationEvent
```

The delivery guarantee is at least once. A crash after broker publication but
before marking the row processed can cause a duplicate, so consumers must be
idempotent. This pattern closes the gap between committing business data and
eventually publishing the corresponding Integration Event; it does not make
the database and broker one atomic resource.

## Conclusion

The Transactional Outbox preserves the local atomic write and supports reliable
eventual publication. It does not promise exactly-once processing.
