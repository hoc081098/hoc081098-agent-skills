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

- **Audit:** inspect and report; do not edit, commit, tag, push, publish, or
  create a hosted release.
- **Prepare:** update the version, release notes, and intended references; run
  all gates. Do not publish, tag, or push.
- **Publish:** includes preparation, but actual publication still requires
  explicit authorization for the exact package and version after the dry-run
  result is known.

A request to “prepare”, “validate”, “cut”, or “get ready for” a release does
not authorize `dart pub publish`, tag creation, pushing, or a GitHub release.
Treat those as separate external mutations. Do not add `--force` merely to
bypass an interactive confirmation.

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
5. Run formatting, analysis, tests, documentation validation, package-content
   validation, and `dart pub publish --dry-run` as detailed in the checklist.
   Stop on a failure or unexplained warning. Never report release readiness
   from a partial gate.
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
