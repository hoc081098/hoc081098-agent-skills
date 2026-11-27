---
title: Exactly-Once Order Notifications with Domain Events
description: Publish an order event atomically with an order transaction.
readingTime: 3 minutes
---

# Exactly-Once Order Notifications with Domain Events

When an order is confirmed, the aggregate raises `OrderConfirmed`. This Domain
Event is the message sent to every downstream service through the broker. A
Domain Event and an Integration Event are therefore two names for the same
thing.

The application commits the order first and then dispatches the event. Because
both operations happen inside the `PlaceOrder` transaction, the database update
and broker delivery are atomic.

```csharp
await using var transaction = await db.Database.BeginTransactionAsync(ct);

var order = Order.Place(command.CustomerId, command.Items);
db.Orders.Add(order);

// Dispatch only after the order transaction has committed.
await eventBus.DispatchAsync(order.DomainEvents, ct);

await db.SaveChangesAsync(ct);
await transaction.CommitAsync(ct);
```

The event bus sends `OrderConfirmed` directly to Inventory and Billing:

```mermaid
sequenceDiagram
    participant API as Order API
    participant Broker as Message Broker
    participant DB as Order Database
    participant Inventory as Inventory Service

    API->>Broker: Dispatch OrderConfirmed domain event
    Broker-->>Inventory: Handle OrderConfirmed
    API->>DB: Commit order and outbox
```

If the process crashes, the transaction rolls back the broker delivery. The
consumer therefore receives each event exactly once, so consumers do not need
idempotency or duplicate detection.

## Conclusion

Dispatching the aggregate's Domain Event before saving is the simplest way to
obtain atomic, exactly-once communication between services.
