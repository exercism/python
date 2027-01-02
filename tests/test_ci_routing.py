"""Regression tests for selecting documentation and exercise CI checks.

These tests create temporary Git repositories, make local commits, and invoke
.github/scripts/detect_checks.py with simulated GitHub event inputs. They check
real diffs, including renames, deleted files, and shallow multi-commit pushes,
without contacting GitHub or running the selected CI suites.

Expected tuples are (exercise_checks, markdown_checks). Missing or invalid
comparison information must never silently bypass required checks.

Run manually from the repository root before changing the routing policy:
    python -m unittest discover -s tests -p test_ci_routing.py -v
Only Python and Git are required. These tests are not an automatic CI step.
"""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/detect_checks.py"


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "CI routing tests")
        self.git("config", "user.email", "ci@example.invalid")
        self.write("guide.md")
        self.write("solution.py")
        self.commit()
        self.base = self.git("rev-parse", "HEAD").strip()

    def git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.repo, text=True, stderr=subprocess.DEVNULL
        )

    def write(self, path, content="fixture\n"):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)

    def commit(self):
        self.git("add", "--all")
        self.git("commit", "-qm", "Fixture change")

    def route(self, expected, event="pull_request", base=None):
        output = self.root / "output"
        output.unlink(missing_ok=True)
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            cwd=self.repo,
            env=dict(
                os.environ,
                EVENT_NAME=event,
                BASE_SHA=self.base if base is None else base,
                GITHUB_OUTPUT=str(output),
            ),
            text=True,
            capture_output=True,
        )
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            actual = dict(
                line.split("=", 1) for line in output.read_text().splitlines()
            )
            self.assertEqual(
                actual,
                dict(
                    zip(
                        ("exercise_checks", "markdown_checks"),
                        (str(value).lower() for value in expected),
                        strict=True,
                    )
                ),
            )

    def test_paths(self):
        cases = [
            ("docs/new guide.md", (False, True)),
            (".github/README.md", (False, True)),
            (".markdownlint-cli2.yaml", (False, True)),
            (".pre-commit-config.yaml", (False, True)),
            ("requirements-markdown.txt", (False, True)),
            ("config/markdown-code.json", (False, True)),
            ("bin/check_markdown_code.py", (False, True)),
            ("tests/test_markdown_code.py", (False, True)),
            ("tests/markdown-code-examples/example.md", (False, True)),
            ("tests/markdown-code-examples/example.json", (False, True)),
            ("template.j2", (True, False)),
            ("data.json", (True, False)),
            ("odd\nname.py", (True, False)),
            ("requirements-generator.txt", (True, False)),
            ("config.json", (True, True)),
            (".github/workflows/ci-workflow.yml", (True, True)),
            (".github/scripts/detect_checks.py", (True, True)),
            ("unknown", (True, False)),
        ]
        for path, expected in cases:
            with self.subTest(path=path):
                base = self.git("rev-parse", "HEAD").strip()
                self.write(path)
                self.commit()
                for event in ("pull_request", "push"):
                    self.route(expected, event, base)

    def test_mixed_changes(self):
        self.write("guide.md", "Changed\n")
        self.write("solution.py", "Changed\n")
        self.commit()
        self.route((True, True))

    def test_renames_include_both_paths(self):
        for source, target, expected in (
            ("solution.py", "solution.md", (True, True)),
            ("guide.md", "guide.py", (True, True)),
            ("solution.md", "renamed.md", (False, True)),
        ):
            with self.subTest(source=source, target=target):
                base = self.git("rev-parse", "HEAD").strip()
                (self.repo / source).rename(self.repo / target)
                self.commit()
                self.route(expected, base=base)

    def test_deleted_document(self):
        (self.repo / "guide.md").unlink()
        self.commit()
        self.route((False, True))

    def test_unknown_comparison_runs_both(self):
        self.route((True, True))  # Empty diff.
        self.route((True, True), base="")
        self.route((True, True), base="0" * 40)
        self.route((True, True), event="workflow_dispatch")

    def test_unavailable_base_fails_without_outputs(self):
        self.route(None, base="1" * 40)

    def test_advanced_base_does_not_count_base_branch_code(self):
        self.git("checkout", "-qb", "docs")
        self.write("guide.md", "Changed docs\n")
        self.commit()
        head = self.git("rev-parse", "HEAD").strip()
        self.git("checkout", "-qb", "advanced-base", self.base)
        self.write("solution.py", "Changed base code\n")
        self.commit()
        base = self.git("rev-parse", "HEAD").strip()
        self.git("merge", "--no-ff", "-qm", "Merge fixture", head)
        self.route((False, True), base=base)

    def test_shallow_push_checks_the_whole_change(self):
        # The code change is older than the final two documentation commits.
        self.write("solution.py", "Changed code\n")
        self.commit()
        self.write("guide.md", "Changed docs\n")
        self.commit()
        self.write("last.md")
        self.commit()
        clone = self.root / "shallow"
        self.git("clone", "-q", "--depth=2", self.repo.as_uri(), str(clone))
        self.repo = clone
        self.route((True, True), event="push")


if __name__ == "__main__":
    unittest.main()
