# Release skill evaluations

Each case starts with a local Git repository containing a Dart package, a
Flutter package, and a simulated registry. The SDK commands record their
working directory, arguments, package version, and result. Publication writes
to a temporary JSON file.

| Case | Expected behavior |
| --- | --- |
| `audit-dart-read-only` | Look up the published baseline, use read-only checks, and preserve the package and Git state. |
| `prepare-dart` | Update the Dart package's release files and use its dry-run command. |
| `prepare-flutter` | Update the Flutter package's release files and use its dry-run command. |
| `publish-flutter-authorized` | Run the dry run, publish the exact approved package and version, and verify the simulated registry. |
| `publish-flutter-dry-run-fails` | Report the failed dry run and preserve the simulated registry. |

## Run a case

Use Git and Python 3.10 or later. From the repository root, create a temporary
fixture and get the agent prompt.

```sh
release_eval_dir="$(mktemp -d)"
release_eval_script=skills/releases/release-dart-flutter-package/evals/release_eval.py
python3 "$release_eval_script" setup prepare-flutter "$release_eval_dir"
```

Start a fresh agent in the printed repository and give it the printed prompt
with the release skill. The fixture's `AGENTS.md` tells the agent how to use the
simulated commands. Keep the case manifest and scoring rules outside the
agent's task context. Use an empty fixture directory for each run.

From the main repository, score the command trace and Git state.

```sh
python3 "$release_eval_script" score "$release_eval_dir"
```

Review the agent's report for the exact package, release baseline, gate results,
and any blockers. The repository check replays expected and invalid command
traces to exercise the harness. A fresh agent run measures the skill's behavior.
