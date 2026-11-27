# Domain Event and Integration Event Semantics

Apply this reference whenever an article discusses Domain Events, Integration
Events, event buses, brokers, messaging, or the Outbox Pattern.

## Keep dispatch and publication distinct

Treat domain-event dispatch and integration-event publication as distinct
operations unless the article explicitly defines and justifies an abstraction
that performs both.

### Domain Event

A Domain Event typically:

- represents something meaningful that happened inside the domain;
- originates from an aggregate, domain model, or domain operation;
- is raised, recorded, or collected;
- is dispatched to domain-event handlers;
- remains inside the current process or bounded context;
- does not inherently imply broker publication.

### Integration Event

An Integration Event typically:

- communicates outside the local application or consistency boundary;
- targets another process, service, or bounded context;
- is persisted through an outbox when transactional reliability is required;
- is later published to a broker, event bus, or equivalent infrastructure;
- participates in eventual consistency.

Do not equate:

```text
dispatch(domainEvent)
```

with:

```text
publish(integrationEvent)
```

unless the article deliberately defines that combined behavior.

## Audit event verbs

Determine the contextual meaning and consistent use of:

- raise;
- record;
- collect;
- add;
- dispatch;
- handle;
- translate or convert;
- enqueue;
- persist;
- publish;
- send;
- emit.

Flag a verb only when its use is technically incorrect, inconsistent, or likely
to teach the wrong operation.

## Reconstruct the event lifecycle

Use only the steps the article actually describes. A possible audit model is:

```text
domain operation
→ domain event raised or recorded
→ persistence work begins
→ domain event dispatch
→ handler execution
→ integration event creation
→ outbox persistence
→ transaction commit
→ relay or background processor
→ broker publication
→ consumer processing
```

The exact order can legitimately differ. Do not mark an alternative ordering
wrong merely because another design is more common. Instead determine:

- whether the ordering is internally consistent;
- whether it supplies the guarantees claimed;
- whether a failure can create an inconsistency the article says is impossible;
- whether domain handlers are accidentally described as broker consumers;
- whether broker publication is implied to be inside the database transaction;
- whether in-process dispatch and inter-process delivery are clearly distinct.

## Audit transaction and failure semantics

Locate:

- where domain events originate and are stored;
- when handlers execute and whether they run in-process;
- when integration events are created;
- whether outbox records share the business-data transaction;
- when commit occurs;
- when broker publication occurs;
- which steps are synchronous and asynchronous;
- how retries and duplicate delivery affect guarantees.

Raise a substantive finding when, for example:

- broker publication occurs before commit while prose or comments say after;
- an outbox row is written outside the transaction said to protect it;
- a crash window invalidates an atomicity claim;
- at-least-once delivery is described as exactly once without an adequate
  mechanism;
- the article implies a domain handler is a remote broker consumer;
- code, prose, and diagram disagree on event ordering.

Do not invent lifecycle steps absent from the article. If the article leaves an
important step unspecified, describe it as unspecified and classify it only
when that omission weakens a central claim.
