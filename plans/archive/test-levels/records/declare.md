---
gist: "Read me when: you need the proof that the full test level of this repository is declared, valid and fresh."
---

# Declare record

runner-commit: 866c80f162ca8697a345dbeb5933a33c8434e8ce
validator: ok
full-level: passed
ids-equal-to-audit: yes
verdict: fresh

## Notes

- Checked commit: `92e5dbc` (tree `1125ec178f36`). It holds `test-levels.toml` and `tests/test_levels_parity.py`. This record and the step file came after it. They change the tree, so a new `evidence.py status` on a later head says stale until the driver runs acceptance again. That is expected.
- `python3 -I <runner>/lib/levels.py validate test-levels.toml` printed `levels: ok test-levels.toml`.
- `python3 -I <runner>/lib/checkpoint.py check . test-levels <scratch>/rt/test-levels 92e5dbc --level full` ended with `CHECK PASSED: full at 92e5dbcd140d tree 1125ec178f36`. Total 10.7 s. Suite command: 10.3 s.
- `python3 -I <runner>/lib/suite_ids.py compare <audit IDs> <check IDs>` exited 0: 99 IDs before, 107 after. The 8 new IDs are the tests of `tests/test_levels_parity.py`. No audit ID is missing or changed.
- `python3 -I <runner>/lib/evidence.py status . test-levels <scratch>/rt/test-levels` printed `verdict fresh: all conditions hold`.
- Report split: the audit says `report-split: no`, so the suite command is the documented one with `-v`.
- Known differences between the workflow and the full level (named in the parity test):
  1. The install step writes to `$GITHUB_PATH`. The full level sets `controls_bin` in the same command.
  2. The controls command has no `--report`. The upload is a CI action.
  3. The suite command has `-v`, so that the runner can read the test IDs.
- `ci_only`: `secret_guard.py --range "$BASE_SHA..$HEAD_SHA"`. It needs a pull request.
- Skipped: hosted CI on the exact head. Reason: it needs a pull request and a push, which this step must not do. Remaining risk: the hosted run can differ from the local run. Next check: after the PR, run `gh pr checks <PR>` on the exact head.
