# Audit record

base-commit: 73243b0df70609b17a89b92becd7ccfeb727ad20
python-version: 3.12.3
suite-command: python3 -m unittest discover -v -s tests
id-format: unittest-verbose
runs: 3
ci-command: context.yml: python3 scripts/secret_guard.py --tracked
ci-command: context.yml: python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"
ci-command: context.yml: python3 -c 'from scripts.check_context import pinned, ensure_environment; print(ensure_environment(*pinned()).parent)' >> "$GITHUB_PATH"
ci-command: context.yml: python3 -m deterministic_controls check --root . --profile ci --format json --report "$RUNNER_TEMP/controls.json"
ci-command: context.yml: python3 scripts/plan_preflight.py --all
ci-command: context.yml: python3 -c 'import deterministic_controls'
ci-command: context.yml: python3 -m unittest discover -s tests
run-1-seconds: 11.2
run-1-exit: 0
run-1-ids: 99
run-1-id-hash: 5a30d233f07deee8
run-2-seconds: 10.6
run-2-exit: 0
run-2-ids: 99
run-2-id-hash: 5a30d233f07deee8
run-3-seconds: 10.4
run-3-exit: 0
run-3-ids: 99
run-3-id-hash: 5a30d233f07deee8
report-split: no
median-seconds: 10.6
ids-equal: yes
result: pass

## Notes

- Tests that hosted CI does not run: none. The CI command `python3 -m unittest discover -s tests` runs all tests.
- Commands not run on the host: the pull-request-only range guard (`secret_guard.py --range`) needs `BASE_SHA` and `HEAD_SHA` from a pull request. The upload of the controls report is a CI action. Also, the audit ran only the suite command, not the other CI commands.
- Two commands for the suite. The CI command is `python3 -m unittest discover -s tests`. It prints no test IDs. The first audit run with it gave `result: fail (ids not read)` (median 10.4 s). The record above comes from the same command with `-v` added: `python3 -m unittest discover -v -s tests`. `f02-declare` must use this form, or write a test that checks the parity.
- Median time: 10.6 seconds.
