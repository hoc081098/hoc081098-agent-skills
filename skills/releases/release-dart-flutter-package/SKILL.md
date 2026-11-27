---
name: release-dart-flutter-package
description: Prepare, validate, and optionally publish releases of versioned Dart or Flutter packages. Use for release-readiness audits, version bumps, changelog promotion, pub.dev dry runs, or explicit package publication; not for ordinary app deployment or dependency-only maintenance.
---

# Release Dart or Flutter Package

Produce a release in which the public diff, semantic version, changelog,
documentation, package contents, and repository state agree.

For any release audit, preparation, or publication task, read
[references/release-checklist.md](references/release-checklist.md) before
acting. Use it as a read-only audit when the user asks only whether a package is
ready.

## Respect the repository contract

Read repository instructions, release documentation, CI workflows,
`pubspec.yaml`, `CHANGELOG.md`, recent tags, and the latest published version
before deciding the workflow. Repository-specific commands and stricter
policies override this generic skill. In a monorepo, resolve the exact package
and run commands from its package directory; do not widen the release to sibling
packages without authorization.

## Distinguish preparation from publication

- **Audit:** inspect and report. Use existing gate results and run read-only
  checks in the checkout. Report gates that still need evidence. Run checks that
  generate files, such as `dart doc`, in a disposable copy if execution is needed.
  Preserve the working tree, Git history and refs, and publication state.
- **Prepare:** update the version, release notes, and intended references; run
  all gates. Do not publish, tag, or push.
- **Publish** covers preparation and publication after the dry run succeeds.
  Use the authorization already given for the exact package and version.

Treat “prepare”, “validate”, “cut”, and “get ready for” as preparation requests.
Confirm scope for publication, tags, pushes, and hosted releases when the
request or repository workflow leaves it unclear. Preserve interactive
confirmation unless the authorized release workflow specifies otherwise.

## Required workflow

1. Establish the previous published/tagged baseline and compare it with the
   intended release commit. Classify the actual public API and behavior diff;
   do not infer the version bump from commit messages alone.
2. Check the requested version against semantic versioning and repository
   policy. Flag an incompatible target before editing.
3. Prepare a complete changelog section with the exact target version and the
   repository's date style. Remove placeholders and describe breaking changes,
   migrations, deprecations, behavior changes, SDK constraints, and notable
   fixes that appear in the diff.
4. Update every current reference that intentionally tracks the package
   version. Audit search hits rather than applying a repository-wide blind
   replacement; preserve historical changelog entries and intentional
   compatibility examples.
5. For preparation and publication, run formatting, analysis, tests,
   documentation validation, package-content validation, and the publish dry
   run for the package type. Use the commands in the checklist. Resolve failures
   and unexplained warnings before reporting release readiness.
6. Review the final diff and package file list for unrelated work, secrets,
   drafts, generated output, or missing public documentation. Stage and commit
   only when requested, using the repository's commit convention.
7. If publication is explicitly authorized, re-check the exact package,
   version, commit, clean state, and dry-run immediately before publishing.
   Follow repository policy for tags, pushes, and hosted release notes; none is
   implied by successful pub publication.

After publishing, verify that the new version is visible from the intended
registry. A published version is immutable: if its contents are wrong, do not
attempt to overwrite it; prepare a new version.

## Output

Report the package and target version, the release baseline and reason for the
version bump, any files changed, and the result of each required check. Include
the dry-run result and blockers that remain. After publication, link to the
verified registry entry.
