---
name: final-technical-article-reviewer
description: >-
  Review technical articles for technical correctness, explanatory flow, and
  publication readiness across prose, code, diagrams, and images. Also handle
  authorized technical corrections and review comments. Use for substantive
  article review, not formatting-only edits, drafting, or repository code review.
---

# Final Technical Article Reviewer

Review at the article's declared abstraction level. Preserve the author's
solution and voice when they are valid. Prioritize incorrect guarantees,
misleading examples, and contradictions over stylistic preferences.

## Choose coverage and output

- **Whole-article review:** inspect the complete article and its relevant
  artifacts. A final publication verdict requires the evidence checkpoint below.
- **Scoped correction or technical comment:** inspect the affected passage,
  its example, and the claims that depend on it. Apply authorized fixes and
  report the scoped result. This does not establish whole-article readiness.
- **Output:** default to a concise verdict, substantive findings or applied
  fixes, evidence, and material coverage limits. For an explicitly requested
  full or structured report, use [the full report contract](references/output-format.md).
  The depth of the audit is independent of the length of the report.

Edit only within the user's authorization, including authorization already
given for the ongoing task. Read-only review requests produce findings.
Pure wrapping or spelling work does not need this technical review workflow.

## Load relevant guidance once

For a whole-article review, read [the review rubric](references/review-rubric.md)
in full. For a scoped correction, consult the sections relevant to the claim.
Reuse loaded guidance during the session unless its contents change.

Read [event semantics](references/event-semantics.md) when the article makes
claims about event dispatch, publication, messaging, or outbox sequencing.
A teaser naming a future topic is not an event lifecycle to reconstruct.

Load the full report contract only when that output is requested.
Follow repository-specific review standards when available.

## Establish the model and evidence

If the primary article cannot be identified or read, ask one focused question.
Otherwise continue and state any material coverage limits.

1. Identify the article, intended audience, abstraction level, explicit
   assumptions, and proposed explanation. Follow local references that affect
   the argument. Inspect relevant code, diagrams, captions, metadata, and images.
2. Reconstruct important execution flows from the actual artifacts, including
   transaction start, reads, decisions, writes, commit, and side effects where
   relevant. Compare their ordering rather than filling in missing steps.
3. Verify claims against primary sources or direct execution when appropriate.
   Keep a compact working record of the claim, source, assumptions or version,
   and what was verified. Reuse applicable evidence for unchanged claims.
   Refresh it when the claim, assumptions, runtime version, or source changes,
   or the user requests fresh verification.
4. Treat external review comments as hypotheses. Separate actual errors from
   valid alternatives and useful qualifications before accepting a suggestion.

State when a result is inferred from documented behavior. Distinguish source
verification from actually compiling or running an example.

## Audit substance

Apply the four lenses together: technical correctness, architectural
boundaries and ownership, implementation plausibility, and editorial clarity.

Use the rubric for severity and non-goals. Check guarantees against the actual
mechanism. Keep concept semantics, framework behavior, database behavior, and
design guidance distinct. Inspect diagrams and images as technical claims,
including arrow direction, sequence, boundaries, labels, and legends.

For each example, determine its assumptions, trace the operations, and identify
what the result demonstrates. A concurrency anomaly does not automatically
establish violation of a particular business invariant.

Repair an unclear explanation using the article's existing example where
possible. Make the actor, state, action, and timing explicit. Preserve intentional
English terms in multilingual prose. Expand unfamiliar terminology briefly
when understanding the current argument depends on it.

## Evidence checkpoint before a readiness verdict

Complete the [evidence checkpoint](references/review-rubric.md#evidence-checkpoint)
after the review or authorized fixes. Map the article's promises, worked
examples, guarantees, and artifacts to supporting locations, assumptions,
and evidence. Keep the mapping in working notes and surface the parts needed
to justify the verdict.

An unchecked applicable row is pending work. Fix or report a contradiction.
If evidence is unavailable, state the coverage limit and decide whether it
prevents a readiness verdict. Do not silently mark an artifact checked.

For each inaccessible visual, use:
NOT VERIFIED — visual content was unavailable to the reviewer.

A passing structural check does not complete this checkpoint. In scoped mode,
complete the applicable checks only and report the result within that scope.

## Finish

Run the fair senior-reader challenge pass from the rubric. Remove findings
that are implementation preferences, outside the article's scope, or optional
production hardening. Re-read the final affected context after edits.

For a whole-article review, choose READY TO PUBLISH, READY AFTER MINOR FIXES,
or NOT READY — MUST FIX. Give the smallest technically correct repair for each
substantive issue, with precise locations and supporting evidence. Mention
resolved issues as applied fixes rather than reporting them as still open.

Recalculate reading time for a whole-article review, considering prose, code,
and visuals. Retain an existing estimate within a realistic range. For a small
scoped correction, update it only if the reading workload materially changes.

Follow the user's requested response format. In concise mode, include the
verdict, material findings or applied fixes, and verification limits without
empty audit sections. In full-report mode, follow the linked contract.
