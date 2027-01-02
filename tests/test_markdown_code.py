"""Regression tests for the Markdown Python-example checker's command-line interface.

Each test copies documents from tests/markdown-code-examples into a temporary
project, supplies an explicit file list, and runs bin/check_markdown_code.py.
The fixtures include deliberately broken examples to verify useful filename,
line-number, and expected-versus-actual diagnostics. They are separate from the
reviewed teaching documents checked by the contributor hook and CI.

These tests also cover shared state within a document, isolation between
files, explicit setup and skip markers, fence handling, and execution timeouts.
Plain Python must be syntax-checked without execution unless marked as setup.
"""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "markdown-code-examples"


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "Markdown examples"
    (root / "bin").mkdir(parents=True)
    shutil.copyfile(
        ROOT / "bin/check_markdown_code.py", root / "bin/check_markdown_code.py"
    )
    for path in FIXTURES.glob("*.md"):
        shutil.copyfile(path, root / path.name)
    return root


def check(project, *files, timeout=5, arguments=()):
    (project / "scope.json").write_text(
        json.dumps(dict(files=list(files), timeout_seconds=timeout))
    )
    return subprocess.run(
        [
            sys.executable,
            "bin/check_markdown_code.py",
            "--config",
            "scope.json",
            *arguments,
        ],
        cwd=project,
        env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", NO_COLOR="1"),
        text=True,
        capture_output=True,
        timeout=20,
    )


@pytest.mark.parametrize(
    "name",
    [
        "valid-repl.md",
        "run-setup.md",
        "nested-fences.md",
        "longer-closing-fences.md",
        "syntax-override.md",
        "doctest-options.md",
    ],
)
def test_valid_examples_and_document_state(project, name):
    before = (project / name).read_bytes()

    result = check(project, name)

    assert result.returncode == 0, result.stderr
    assert (project / name).read_bytes() == before
    assert "Markdown Python: 1 file" in result.stdout
    if name == "longer-closing-fences.md":
        assert "2 REPL examples" in result.stdout
    if name == "run-setup.md":
        assert "1 setup block executed" in result.stdout
    if name == "doctest-options.md":
        assert "1 skipped" in result.stdout


def test_plain_python_is_compiled_without_execution(project):
    result = check(project, "plain-syntax.md")

    assert result.returncode == 0, result.stderr
    assert "1 Python block syntax-checked, 0 setup blocks executed" in result.stdout
    assert not (project / "MUST_NOT_EXIST").exists()


def test_mismatch_reports_markdown_line_expected_and_actual(project):
    result = check(project, "wrong-output.md")

    assert result.returncode == 1
    assert "wrong-output.md:4: REPL output differs" in result.stderr
    assert "Expected:\n    5" in result.stderr
    assert "Got:\n    4" in result.stderr


@pytest.mark.parametrize(
    "name, message",
    [
        ("syntax-error.md", "syntax-error.md:4: SyntaxError:"),
        ("malformed-prompt.md", "malformed-prompt.md:5:"),
        ("incomplete-repl.md", "IndentationError:"),
        ("mixed-example.md", "plain code before >>> needs a separate Python block"),
        ("unclosed-fence.md", "unclosed code fence"),
        ("short-backtick-close.md", "short-backtick-close.md:3: unclosed code fence"),
        ("two-backtick-close.md", "two-backtick-close.md:3: unclosed code fence"),
        ("short-tilde-close.md", "short-tilde-close.md:3: unclosed code fence"),
        (
            "backtick-admonition.md",
            "backtick-admonition.md:3: Exercism admonitions require tilde fences",
        ),
        (
            "mismatched-admonition.md",
            "mismatched-admonition.md:3: unclosed Exercism admonition",
        ),
        ("dangling-marker.md", "annotation must immediately precede a Python fence"),
        ("wrong-language.md", "annotation must apply to a Python fence"),
        ("empty-skip-reason.md", "skip: <reason>"),
        ("run-failure.md", "run-failure.md:6: ValueError: missing fixture"),
    ],
)
def test_errors_are_actionable_and_not_silent_skips(project, name, message):
    result = check(project, name)

    assert result.returncode == 1
    assert message in result.stderr


def test_intentional_skip_requires_and_reports_its_reason(project):
    result = check(project, "intentional-fragment.md")

    assert result.returncode == 0, result.stderr
    assert "skipped: incomplete class skeleton shown for explanation" in result.stdout
    assert "1 skipped" in result.stdout


def test_document_namespaces_are_isolated(project):
    result = check(project, "isolation-a.md", "isolation-b.md")

    assert result.returncode == 1
    assert "isolation-b.md:4: NameError:" in result.stderr


def test_nonterminating_example_is_stopped(project):
    result = check(project, "hangs.md", timeout=0.3)

    assert result.returncode == 1
    assert "examples timed out after 0.3 seconds" in result.stderr


def test_missing_configured_file_is_a_failure(project):
    result = check(project, "missing.md")

    assert result.returncode == 1
    assert "missing.md:1:" in result.stderr


def test_explicit_file_selection_does_not_expand_reviewed_scope(project):
    selected = check(
        project, "valid-repl.md", "wrong-output.md", arguments=("valid-repl.md",)
    )
    outside = check(project, "valid-repl.md", arguments=("plain-syntax.md",))

    assert selected.returncode == 0, selected.stderr
    assert "1 file" in selected.stdout
    assert outside.returncode == 1
    assert "outside reviewed scope" in outside.stderr
