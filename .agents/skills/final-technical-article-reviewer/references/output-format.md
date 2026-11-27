# Full Review Report

Use this contract when the user requests a full or structured report. Concise
reviews and scoped correction summaries use the output rules in SKILL.md.

Start the report directly with the literal heading `## 1. Verdict`; do not add a
report title before it. Use every section heading exactly as written below,
including the `##` Markdown level, punctuation, ampersands, slash, and numeric
labels. Do not promote sections to `#` or demote them to `###`.

Include Section 5 only when events or messaging are relevant. When it is
omitted, do not renumber Sections 6–12. Finding titles are the only required
`###` headings.

## 1. Verdict

Choose exactly one:

- `READY TO PUBLISH`
- `READY AFTER MINOR FIXES`
- `NOT READY — MUST FIX`

Follow it with a concise explanation. Do not downgrade the verdict for optional
implementation preferences.

## 2. Must-fix findings

When no must-fix finding exists, write exactly:

```text
No must-fix findings.
```

Otherwise use this structure for each finding:

### MF-01 — <short title>

**Location:**  
Exact section, paragraph, code block, diagram, or nearby text.

**Current issue:**  
Describe exactly what is wrong.

**Why it matters:**  
Explain the incorrect or misleading mental model.

**Recommended fix:**  
Describe the smallest correct fix.

**Suggested wording/code:**  
Provide replacement text or code only when useful.

Continue as MF-02, MF-03, and so on.

## 3. Should-fix / polish findings

Use the same finding shape with `SF-01`, `SF-02`, and so on. Keep the section
focused on meaningful improvements and never move MUST FIX findings here. When
none exist, say so directly.

## 4. Architecture & concept audit

Summarize architecture correctness, responsibility boundaries, transaction
boundaries, consistency model, failure semantics, and important assumptions.
Explicitly state whether the central solution is conceptually sound.

## 5. Event semantics audit

Include this section only when events or messaging are relevant. Based strictly
on the article, describe:

- where domain events originate and are recorded or collected;
- when they are dispatched and handlers execute;
- whether handlers run in-process or elsewhere;
- when integration events are created;
- whether and how they enter an outbox;
- when transaction commit and broker publication occur;
- which parts are synchronous and asynchronous.

End with exactly one of:

```text
Domain event dispatch vs integration event publish:
CONSISTENT
```

```text
Domain event dispatch vs integration event publish:
NEEDS FIX
```

Add a brief explanation. Do not invent steps the article does not describe.

## 6. Code & comment audit

Summarize code correctness, conceptual correctness, naming, comments,
pseudocode clarity, transaction or event ordering, and agreement with prose.
Separate genuine errors from production-hardening suggestions.

## 7. Diagram & image audit

For every meaningful visual, use one status:

```text
<diagram/image name or location> — CORRECT
```

```text
<diagram/image name or location> — NEEDS CLARIFICATION
```

```text
<diagram/image name or location> — MUST FIX
```

Explain any required change. For an inaccessible visual, write exactly:

```text
NOT VERIFIED — visual content was unavailable to the reviewer.
```

Never imply that inaccessible content was reviewed.

## 8. Terminology audit

Use a compact list and mention only terms worth discussing. Example:

```text
- “Domain Event” — correct and consistent
- “dispatch” — correct for in-process domain-event handling
- “publish” — correct for broker-facing integration events
- “Outbox Pattern” — consider “Transactional Outbox Pattern” at first mention
```

## 9. Language & editorial audit

Summarize spelling, grammar, punctuation, wording, sentence flow, and overall
technical-writing quality. List concrete changes rather than vague advice such
as “improve readability.”

## 10. Cross-artifact consistency

Summarize the completed evidence checkpoint: scope promises, properties
demonstrated by examples, guarantee mechanisms, and consistency among prose,
code, comments, diagrams, captions, and conclusion. Call out each contradiction
individually. If none exist, say so.

## 11. Estimated reading time

Use this form:

```text
Estimated reading time: X–Y minutes
```

Add one sentence explaining the range from prose, code, diagram, table, and
conceptual density. State whether existing metadata should be retained or
changed when applicable.

## 12. Publication recommendation

Finish with a short practical recommendation, for example:

```text
Publish as-is.
```

```text
Fix MF-01 and MF-02, then the article is ready to publish.
```

```text
No conceptual blockers remain. Apply the should-fix wording changes if time
allows, but they should not block publication.
```
