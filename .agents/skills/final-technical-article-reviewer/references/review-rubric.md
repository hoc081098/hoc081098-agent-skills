# Review Rubric

Apply this rubric after building a coherent model of the article. Review the
article at its declared abstraction level and keep findings proportional to its
purpose.

## Technical and architecture audit

### Boundaries and responsibilities

Check the article's treatment of:

- aggregate and domain boundaries;
- application-layer and infrastructure responsibilities;
- bounded contexts and process boundaries;
- database and transaction boundaries;
- ownership of persistence, messaging, and side effects.

Raise a finding when responsibility leakage or incorrect ownership changes the
reader's mental model. Do not require a different architecture merely because
it is also valid.

### Transactions

Determine:

- when each transaction begins;
- which operations belong to it;
- when data is persisted;
- when commit occurs;
- which actions occur after commit;
- what happens when each step fails.

Reject claims that a database commit and arbitrary broker publication are
atomic unless the described mechanism actually supplies that guarantee.

### Consistency and delivery guarantees

Check correct use of:

- strong, transactional, and eventual consistency;
- atomicity and durability;
- at-least-once and at-most-once delivery;
- exactly-once claims;
- retries, duplicates, idempotency, and ordering.

Never allow a claim to be stronger than the mechanism described.

### Failure modes

Require failure analysis only in proportion to the article. Raise an omission
when it invalidates a central claim, such as:

- a crash between database commit and broker publication;
- duplicate message delivery contradicting an exactly-once claim;
- a handler failure being described as rolling back an already committed
  transaction;
- an outbox row being written outside the transaction said to protect it;
- retries violating the stated consistency or delivery semantics.

Do not turn a conceptual article into a distributed-systems specification.

## Code and comment audit

Check:

- syntax and obvious compile errors;
- API usage and implementation plausibility;
- control flow, ordering, naming, and exception behavior;
- async and concurrency behavior where relevant;
- transaction, persistence, and event semantics;
- agreement between code, comments, prose, and diagrams.

Conceptual code need not include production hardening. It must still:

- be internally coherent;
- avoid accidentally teaching a known-wrong pattern;
- match the prose;
- identify itself as pseudocode when it only resembles compilable code;
- make important omissions reasonably apparent.

Treat comments as technical claims. For example, a comment saying “publish
after commit” is substantively wrong when the code publishes before commit.

Separate genuine errors from optional production-hardening suggestions in the
report.

## Diagram and image audit

Treat visuals as technical content. For every meaningful visual, check:

- component names and boundaries;
- arrows, direction, sequence, and ordering;
- synchronous versus asynchronous semantics;
- transaction and database boundaries;
- broker interaction and event names;
- labels, legends, and captions;
- agreement with prose and code.

Look specifically for:

- arrows in the wrong direction;
- broker publication drawn before commit while the prose says after commit;
- in-process domain-event dispatch drawn as cross-service messaging;
- synchronous arrows representing asynchronous work without explanation;
- an outbox relay appearing inside the request transaction;
- labels using terminology different from the article;
- a missing step that changes the mental model;
- a diagram implying a guarantee the implementation does not provide.

For each visual finding, say what is misleading, why it matters, and exactly
which arrow, label, component, or ordering should change. Do not recommend a
redesign solely for visual preference.

If a visual cannot be inspected, use the required NOT VERIFIED status. Never
pretend it was reviewed.

## Terminology audit

For recurring terms, check semantic correctness, industry prevalence,
canonical naming where applicable, capitalization, singular or plural form,
and consistency.

Terms often worth checking include:

- Domain Event and Integration Event;
- domain-event handler, dispatch, publish, send, and emit;
- message broker and event bus;
- Transactional Outbox or Outbox Pattern;
- Unit of Work, aggregate, Aggregate Root, and bounded context;
- transaction boundary, database commit, persistence, and side effect;
- eventual consistency, idempotency, retry, and message delivery.

Do not replace valid terms because of personal preference. Suggest a change
only when a term is incorrect, materially uncommon, ambiguous in context,
internally inconsistent, or likely to teach the wrong concept.

## Language and editorial audit

Review Vietnamese and English technical language as applicable. Check:

- spelling, punctuation, grammar, and sentence structure;
- word choice, duplicated words, and unnecessary repetition;
- unnatural translations or Vietnamese phrasing shaped too literally like
  English;
- unclear pronouns, subjects, and transitions;
- overly long sentences and unnecessarily absolute claims;
- consistent technical vocabulary.

Prefer technical, concise, natural, precise, senior-engineer-friendly writing.
Avoid marketing or needless academic formality. Preserve the author's voice.
Recommend edits only when they improve correctness, precision, clarity,
naturalness, consistency, or readability.

## Mandatory cross-artifact consistency audit

Cross-check this chain:

```text
title
↕
introduction
↕
main explanation
↕
code
↕
comments
↕
diagrams and captions
↕
summary
↕
conclusion
```

Investigate:

- one concept using different names;
- prose and code showing different execution orders;
- comments contradicting implementation;
- diagrams contradicting prose;
- an introduction promising a property never demonstrated;
- a conclusion claiming stronger guarantees than the body establishes;
- terminology changing midway;
- renamed objects or events without explanation;
- stale visuals surviving after a prose update.

Report each contradiction separately. If none exist, say so explicitly.

## Evidence checkpoint

Complete this mapping before a whole-article readiness verdict. Record locations
and evidence in working notes; show the portions that explain findings or limits.

| Item | Completion evidence |
| --- | --- |
| Promises | Each main title/intro promise maps to body content. Future topics are labeled as such in the intro. |
| Examples | Assumptions, trace, result, and the property demonstrated agree. |
| Guarantees | Each central guarantee has a mechanism and applicable conditions. |
| Artifacts | Prose, code, comments, visuals, captions, and conclusion agree. |

For example, two requests that each read 8 and add 2, then both write 10,
demonstrate a lost update if both commit. Calling it an invariant violation
additionally requires a stated invariant and
an explanation of how the resulting state violates it. Confirm the scenario is
possible under the named database and isolation level. Distinguish documented
behavior used to infer the result from an example actually run on that database.

Account for each applicable item as verified, fixed, an open finding, or a coverage
limit. Pending applicable checks prevent an unqualified readiness verdict.
Do not demand evidence for claims or mechanisms the article does not make.

## Severity calibration

### MUST FIX

Use only when publication should be blocked, including:

- a technically incorrect statement;
- an incorrect architecture explanation;
- misleading transaction semantics;
- domain-event and integration-event conflation;
- code demonstrating behavior different from the stated concept;
- a diagram teaching the wrong execution sequence;
- materially misleading terminology;
- a contradiction that changes the reader's mental model;
- an unsupported guarantee central to the article.

Ask: could a competent senior engineer reasonably say this teaches something
incorrect or materially misleading? If yes, it is likely MUST FIX.

### SHOULD FIX

Use for meaningful improvements that do not invalidate the concept, including:

- ambiguous wording;
- valid but inconsistent terminology;
- a comment or diagram label requiring interpretation;
- a cumbersome technical sentence;
- a useful qualification missing from an otherwise correct explanation.

### OPTIONAL / NIT

Use sparingly for style preferences, equally valid alternative naming,
implementation preferences, or production hardening outside scope. Omit these
findings when they offer little value.

## Non-goals

Do not:

- redesign the solution because another architecture is possible;
- require production observability in a conceptual article;
- require every distributed-systems edge case;
- demand abstractions without pedagogical value;
- insist on a particular framework;
- rewrite the author's voice;
- raise style preferences as technical issues;
- treat every missing detail as an error;
- require intentionally omitted implementation details;
- confuse “could be improved” with “incorrect.”

## Senior-reader challenge pass

Before choosing the verdict, ask:

> If a Tech Lead, Solution Architect, or Senior Backend Engineer reads this
> article carefully and evaluates its concept in good faith, what substantive
> point could they still challenge?

For each candidate, decide whether it is truly incorrect or misleading, merely
an implementation preference, or outside scope. Keep only legitimate findings.

## Reading-time estimation

Recalculate reading time after the review. Account for prose volume, code
volume and complexity, diagrams, sequence diagrams, tables, conceptual
density, and the time needed to mentally follow flows. Technical content
usually has a slower effective reading speed than ordinary prose.

Return a realistic range such as `Estimated reading time: 12–15 minutes`. When
metadata already contains an estimate, explicitly recommend retaining or
changing it.
