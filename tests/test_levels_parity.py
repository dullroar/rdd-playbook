"""Check that the full level of test-levels.toml matches the commands of the hosted workflow.

Run me when: you change test-levels.toml or .github/workflows/context.yml.

Standard library only. It does not import code of the runner. It reads only these keys:
levels.full.commands, levels.full.ci_only, levels.full.ci_workflow, levels.full.ids and
levels.full.timeout_minutes.

Known differences between the workflow and the full level (each one is removed before the compare):
1. The workflow install step writes the controls path to "$GITHUB_PATH". The full level
   sets the shell variable `controls_bin` in the same command. A command of the full level
   runs alone in `bash -c`, so it cannot use the GITHUB_PATH of an earlier step.
2. The workflow controls command has `--report "$RUNNER_TEMP/controls.json"`. The full level
   has no report: the upload of the report is a CI action.
3. The workflow suite command has no `-v`. The full level adds `-v` so that the runner can read
   the test IDs (ids = "unittest-verbose"). The audit gave the reason.
"""
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECLARATION = ROOT / "test-levels.toml"
CONTROLS_PREFIX = re.compile(r'^controls_bin=\$\((?P<install>.+)\) && PATH="\$controls_bin:\$PATH" (?P<command>.+)$')
GITHUB_PATH = ' >> "$GITHUB_PATH"'
REPORT = ' --report "$RUNNER_TEMP/controls.json"'
SUITE_WORKFLOW = "python3 -m unittest discover -s tests"
SUITE_LEVEL = "python3 -m unittest discover -v -s tests"


def workflow_commands(text):
    """The `run:` commands of a workflow, also the lines of a `run: |` block."""
    lines = text.splitlines()
    found = []
    i = 0
    while i < len(lines):
        m = re.match(r"^(\s*)(?:- )?run:\s*(.*)$", lines[i])
        i += 1
        if not m:
            continue
        indent, rest = len(m[1]), m[2].strip()
        if rest in ("|", "|-", ">", ">-"):
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > indent):
                if lines[i].strip():
                    found.append(lines[i].strip())
                i += 1
        elif rest:
            found.append(rest)
    return found


def from_workflow(command):
    """Apply the known differences 1, 2 and 3 to a workflow command."""
    if command.endswith(GITHUB_PATH):
        command = command[: -len(GITHUB_PATH)]
    command = command.replace(REPORT, "")
    return SUITE_LEVEL if command == SUITE_WORKFLOW else command


def from_level(command):
    """Split a full-level command that has the `controls_bin` prefix into its install part and its command."""
    m = CONTROLS_PREFIX.match(command)
    return [m["install"], m["command"]] if m else [command]


def differences(workflow, level):
    """List each difference between the workflow commands and the `commands` and `ci_only` of the full level."""
    expected = {from_workflow(c) for c in workflow}
    declared = {part for c in level["commands"] for part in from_level(c)}
    ci_only = set(level.get("ci_only", []))
    found = []
    for command in sorted(expected - declared - ci_only):
        found.append(f"in the workflow, not in the full level: {command}")
    for command in sorted((declared | ci_only) - expected):
        found.append(f"in the full level, not in the workflow: {command}")
    for command in sorted(declared & ci_only):
        found.append(f"in commands and in ci_only: {command}")
    return found


def load_full():
    with DECLARATION.open("rb") as f:
        return tomllib.load(f)["levels"]["full"]


class LevelsParityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.level = load_full()
        cls.workflow_path = ROOT / cls.level["ci_workflow"]
        cls.workflow = workflow_commands(cls.workflow_path.read_text(encoding="utf-8"))

    def test_keys_that_this_test_uses(self):
        self.assertIsInstance(self.level["commands"], list)
        self.assertTrue(self.level["commands"])
        self.assertIsInstance(self.level["ci_only"], list)
        self.assertEqual(self.level["ids"], "unittest-verbose")
        self.assertGreaterEqual(self.level["timeout_minutes"], 10)
        self.assertTrue(self.workflow_path.is_file())

    def test_no_regression_level(self):
        with DECLARATION.open("rb") as f:
            data = tomllib.load(f)
        self.assertEqual(set(data["levels"]), {"full"})
        self.assertNotIn("escalate", data)

    def test_full_level_matches_workflow(self):
        self.assertEqual(differences(self.workflow, self.level), [])

    def test_suite_command_has_verbose_flag(self):
        self.assertIn(SUITE_LEVEL, self.level["commands"])

    def test_workflow_has_commands(self):
        self.assertIn(SUITE_WORKFLOW, self.workflow)

    def test_finds_a_changed_workflow_command(self):
        changed = [c.replace("--tracked", "--all") for c in self.workflow]
        found = differences(changed, self.level)
        self.assertTrue(any("secret_guard.py --all" in f for f in found), found)
        self.assertTrue(any("--tracked" in f for f in found), found)

    def test_finds_a_new_workflow_command(self):
        added = self.workflow + ["python3 scripts/new_check.py"]
        found = differences(added, self.level)
        self.assertEqual(found, ["in the workflow, not in the full level: python3 scripts/new_check.py"])

    def test_finds_a_removed_workflow_command(self):
        removed = [c for c in self.workflow if "plan_preflight" not in c]
        found = differences(removed, self.level)
        self.assertEqual(len(found), 1, found)
        self.assertIn("plan_preflight", found[0])
        self.assertIn("not in the workflow", found[0])


if __name__ == "__main__":
    unittest.main()
