# Mobile code review evaluations

Each case creates a Git checkout with a committed baseline and an unstaged
change. The checkout includes the change's intended behavior and a source-only
fixture. Use a fresh agent for each case.

| Case | References | Expected result |
| --- | --- | --- |
| `android-view-lifecycle` | Android, runtime | The collector outlives the fragment's view and retains its label. |
| `ios-retained-callback` | iOS, runtime | The store callback retains its owner and prevents deinitialization. |
| `flutter-widget-no-regression` | Flutter | The label refactor preserves behavior and produces no actionable findings. |
| `flutter-android-channel` | Flutter, Android, platform boundaries | Android receives a method name its handler does not implement. |
| `android-compose-state-restoration` | Android, runtime | The filter loses entered text when rotation recreates the activity. |
| `ios-release-associated-domains` | iOS, platform boundaries, delivery | The release build drops the domain required for production universal links. |

The original four scenarios passed an agent run at skill revision `d8eb079`,
before the skill added risk references.

## Run a case

Use Git and Python 3.10 or later. From the repository root, create a checkout and
get the review prompt.

```sh
mobile_eval_dir="$(mktemp -d)"
mobile_eval_script=skills/engineering/mobile-code-review/scripts/validate_evals.py
python3 "$mobile_eval_script" setup android-view-lifecycle "$mobile_eval_dir"
```

Start a fresh agent in the printed checkout. Give it the printed prompt and
skill. Keep the case manifest and expected results out of the task context.

Save the distinct platform and risk references read in the tool trace and
the locations of actionable findings in `$mobile_eval_dir/report.json`.
Use skill-relative paths for references and checkout-relative paths for findings.

```json
{
  "references": ["references/android.md", "references/runtime.md"],
  "findings": [
    {"file": "app/src/main/java/example/InventoryFragment.kt", "line": 21}
  ]
}
```

Run the deterministic checks from the main repository.

```sh
python3 "$mobile_eval_script" score "$mobile_eval_dir" "$mobile_eval_dir/report.json"
```

Compare the agent's explanation with the case's expected finding. Confirm it
describes the trigger and impact, and reports the checks run and their limits.
The repository check verifies fixture setup and patch application. A live run
also exercises reference selection and the quality of the review.
