# Dart and Flutter package release checklist

Use this checklist from the exact package directory. Adapt commands only when
the repository defines an equivalent or stricter gate.

## 1. Resolve the release target

Inspect:

- repository instructions such as `AGENTS.md`, `CONTRIBUTING.md`, and
  `RELEASING.md`;
- `pubspec.yaml`, package type, workspace/monorepo configuration, and example
  packages;
- current branch, working tree, latest relevant tag, and commits since that
  baseline;
- the latest version in the intended registry, not only the version currently
  written in `pubspec.yaml`;
- release-triggering CI workflows and their expected tag/version format.

Preserve unrelated dirty work. If release preparation cannot be isolated from
it, stop and ask the user to commit, stash, or choose a separate worktree.

## 2. Select a semantic version

For packages at or above `1.0.0`:

- incompatible public API or behavior, a higher minimum language/SDK
  requirement, or reduced platform support requires a major bump;
- backward-compatible public functionality requires a minor bump;
- a backward-compatible fix requires a patch bump.

Documentation or build-only work does not justify misclassifying accompanying
public changes. For `0.x` packages, follow the repository's stated policy; if
none exists, apply the Dart ecosystem's pre-1.0 convention: breaking changes
bump the minor version, compatible public additions or fixes bump the patch,
and changes that do not affect public API may use build metadata when the
repository uses it. State the reasoning. Preserve a requested prerelease
channel such as `-dev.1`, `-beta.1`, or `-rc.1`.

Verify that the target is greater than the published version and that its tag
form matches existing repository practice. Do not invent a `v` prefix or
remove one without evidence.

## 3. Make the changelog release-ready

Derive release notes from the diff since the previous published/tagged version,
then verify them against implementation and tests.

The release section must:

- use the exact target version and match the repository's established heading
  and date style;
- contain no release placeholders such as `Unreleased` as the only heading,
  `TBD`, `TODO`, `WIP`, `x.y.z`, `<version>`, or a placeholder date;
- have meaningful content rather than empty categories or generic text such as
  “updates”;
- cover public additions, fixes, behavior changes, deprecations, removals,
  migrations, constraints, and noteworthy tooling changes relevant to
  consumers;
- state evaluation timing, error behavior, or compatibility boundaries when
  those semantics matter;
- preserve all historical release sections unchanged.

Organize notes by concept, public object, or module when that is clearer than
separate `Added` and `Deprecated` buckets. Put a canonical API and its
deprecated predecessor in the same entry so the migration is immediately
visible.

If the repository keeps an empty `Unreleased` section, add the new versioned
section beneath it instead of deleting the convention. Update changelog compare
links when the repository uses them.

## 4. Synchronize version references

Search for the old version, package name, dependency snippets, tag links, and
version constants. Typical locations include:

- root and package `pubspec.yaml` files;
- README installation snippets and badges;
- documentation and runnable examples;
- generated or handwritten version constants;
- sample consumer constraints;
- changelog comparison links and release automation inputs.

Classify every match before editing. Update references intended to show the
current release. Do not rewrite historical changelog entries, old-version
migration examples, compatibility fixtures, or dependency constraints that are
intentionally broader or older.

Repeat the searches after editing and explain any remaining old-version hits.

## 5. Run release gates

Use repository commands first. Otherwise use these defaults:

1. **Whitespace and formatting**

   ```bash
   git diff --check
   dart format --output=none --set-exit-if-changed .
   ```

2. **Dependency resolution**

   Run `dart pub get` for a Dart package or `flutter pub get` for a Flutter
   package when required by the changed metadata or repository workflow.

3. **Static analysis**

   For a pure Dart package:

   ```bash
   dart analyze
   ```

   For a Flutter package or plugin:

   ```bash
   flutter analyze
   ```

   Run both only when the repository's package layout or CI requires both.

4. **Tests**

   For a pure Dart package:

   ```bash
   dart test
   ```

   For a Flutter package or plugin:

   ```bash
   flutter test
   ```

   Include workspace packages, example apps, generated-code checks, and
   platform builds only when the repository or changed surface requires them.

5. **Documentation**

   ```bash
   dart doc --validate-links
   ```

   Also run repository-specific Markdown link, snippet, generated-doc, or
   example-compilation checks. If Dartdoc is not supported for the package,
   record the reason and run the repository's equivalent; do not silently skip
   documentation validation.

6. **Package contents and pub validation**

   For a pure Dart package, run the Dart command. [Dart pub publish](https://dart.dev/tools/pub/cmd/pub-lish)

   ```bash
   dart pub publish --dry-run
   ```

   For a Flutter package or plugin, run the Flutter command. [Flutter package publication](https://docs.flutter.dev/packages-and-plugins/developing-packages#publishing-your-package)

   ```bash
   flutter pub publish --dry-run
   ```

   Run the command from the package being released. Inspect the complete package file
   list and every warning. Confirm that private notes, credentials, temporary
   files, coverage, generated sites, and unintended examples are excluded and
   that required licenses, docs, sources, and metadata are included.

   A dirty working tree can make the dry-run exit non-zero even after content
   validation. Do not call the release ready until the final release state is
   clean and the dry-run succeeds.

Run additional gates such as `pana`, coverage thresholds, code generation,
native builds, or example integration tests when configured by the repository;
do not impose them universally.

## 6. Final review and publication

Before declaring readiness, confirm:

- `pubspec.yaml`, changelog heading, tag plan, and current-version references
  agree on the exact version;
- release notes have no placeholders and accurately cover the baseline diff;
- all required gates passed after the last edit;
- the publish dry-run has no unexplained warning and its file list is correct;
- the release diff contains only intended files;
- the release commit and working tree satisfy repository policy.

Before an explicitly authorized publication, repeat the version, commit, clean
state, and dry-run checks. Run the same publish command with `--dry-run` removed
from the resolved package directory. Treat tag creation, commit push, tag push,
hosted release creation, and announcement as separate actions requiring their
own scope or repository workflow.

After publication, verify the registry page and published metadata. If
publication succeeds but a later step fails, do not republish the same version;
repair the remaining step or prepare a new version as appropriate.
