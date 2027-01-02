"""Regression tests for test-generation diagnostics and retained raw Python.

These checks invoke bin/generate_tests.py in temporary projects using the real
Jinja renderer and Black. Physical fixtures in tests/generator-examples include
valid templates, deliberately malformed templates, local data, and an existing
test file that must survive a failed generation unchanged.

The tests cover generation and --check, formatter failures, --keep-rendered,
missing template dependencies, exercise selection, and batch failure handling.
They do not test exercise solutions or rewrite real exercise files, and they
use local specifications without network access.

Run from the repository root with requirements-generator.txt installed:
    python -m pytest -q tests/test_generate_tests.py
These focused regressions are manual checks for tooling changes, not a CI step.
"""

from pathlib import Path
import os
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = Path(__file__).parent / "generator-examples"


def add_exercise(project, slug, template):
    exercise = project / "exercises" / "practice" / slug
    meta = exercise / ".meta"
    meta.mkdir(parents=True)
    shutil.copyfile(EXAMPLES / template, meta / "template.j2")
    shutil.copyfile(EXAMPLES / "data.json", meta / "track-only-test-data.json")
    tests = exercise / f"{slug.replace('-', '_')}_test.py"
    shutil.copyfile(EXAMPLES / "existing.py", tests)
    return tests


@pytest.fixture
def project(tmp_path):
    project = tmp_path / "generator project"
    (project / "bin").mkdir(parents=True)
    for name in ("generate_tests.py", "githelp.py", "data.py"):
        shutil.copyfile(ROOT / "bin" / name, project / "bin" / name)
    (project / "config").mkdir()
    shutil.copyfile(
        ROOT / "config" / "generator_macros.j2",
        project / "config" / "generator_macros.j2",
    )
    (project / "specs").mkdir()
    (project / "renders").mkdir()
    return project


def generate(project, slug, *options):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["TMPDIR"] = str(project / "renders")
    env["BLACK_CACHE_DIR"] = str(project / "black-cache")
    return subprocess.run(
        [
            sys.executable,
            "bin/generate_tests.py",
            *([] if slug is None else [slug]),
            "--spec-path",
            "specs",
            *options,
        ],
        cwd=project,
        env=env,
        text=True,
        encoding="utf-8",
        capture_output=True,
    )


@pytest.mark.parametrize("check", [False, True], ids=["generate", "check"])
@pytest.mark.parametrize("keep", [False, True], ids=["default", "keep-rendered"])
def test_formatter_failure_preserves_tests_and_reports_raw_render(project, check, keep):
    tests = add_exercise(project, "broken", "invalid.j2")
    original = tests.read_bytes()
    options = (["--check"] if check else []) + (["--keep-rendered"] if keep else [])
    result = generate(project, "broken", *options)

    assert result.returncode == 1
    assert tests.read_bytes() == original
    assert "broken: Black failed (exit status 123)" in result.stderr
    assert "cannot parse" in result.stderr.lower()
    assert "with missing_colon()" in result.stderr
    assert "Traceback (most recent call last)" not in result.stderr
    renders = list((project / "renders").glob("*.py"))
    assert len(renders) == 1
    raw = renders[0]
    assert f"unformatted rendered Python kept at {raw}" in result.stderr
    assert "    with missing_colon()\n        pass\n" in raw.read_text(encoding="utf-8")


@pytest.mark.parametrize("check", [False, True], ids=["generate", "check"])
@pytest.mark.parametrize("keep", [False, True], ids=["default", "keep-rendered"])
def test_success_keeps_only_requested_raw_render(project, check, keep):
    tests = add_exercise(project, "working", "valid.j2")
    if check:
        first = generate(project, "working")
        assert first.returncode == 0, first.stderr
    original = tests.read_bytes()
    options = (["--check"] if check else []) + (["--keep-rendered"] if keep else [])
    result = generate(project, "working", *options)

    assert result.returncode == 0, result.stderr
    formatted = tests.read_text(encoding="utf-8")
    assert " == " in formatted
    assert "🐍 café" in formatted
    if check:
        assert tests.read_bytes() == original
    renders = list((project / "renders").glob("*.py"))
    assert len(renders) == int(keep)
    if keep:
        raw = renders[0]
        assert raw.name.endswith(".raw.py")
        assert f"unformatted rendered Python saved to {raw}" in result.stderr
        source = raw.read_text(encoding="utf-8")
        assert "🐍 café" in source
        assert " == " not in source
        assert source != formatted
    else:
        assert "unformatted rendered Python" not in result.stderr


@pytest.mark.parametrize("keep", [False, True], ids=["default", "keep-rendered"])
def test_check_mismatch_leaves_committed_tests_unchanged(project, keep):
    tests = add_exercise(project, "working", "valid.j2")
    original = tests.read_bytes()
    result = generate(
        project, "working", "--check", *(["--keep-rendered"] if keep else [])
    )

    assert result.returncode == 1
    assert "check failed" in result.stderr
    assert tests.read_bytes() == original
    renders = list((project / "renders").glob("*.py"))
    assert len(renders) == int(keep)
    if keep:
        assert str(renders[0]) in result.stderr


@pytest.mark.parametrize("stop", [False, True], ids=["continue", "stop-on-failure"])
def test_formatter_failure_honors_batch_stop_option(project, stop):
    broken = add_exercise(project, "a-broken", "invalid.j2")
    working = add_exercise(project, "b-working", "valid.j2")
    broken_before = broken.read_bytes()
    working_before = working.read_bytes()
    result = generate(project, "*", *(["--stop-on-failure"] if stop else []))

    assert result.returncode == 1
    assert broken.read_bytes() == broken_before
    assert (working.read_bytes() == working_before) == stop
    assert "Traceback (most recent call last)" not in result.stderr


@pytest.mark.parametrize("pattern", [None, "*"], ids=["default-glob", "explicit-glob"])
def test_non_directory_entries_are_ignored(project, pattern):
    tests = add_exercise(project, "working", "valid.j2")
    original = tests.read_bytes()
    directory = project / "exercises" / "practice"
    files = [directory / ".DS_Store", directory / "notes.txt"]
    for path in files:
        path.write_bytes(b"leave this file alone")

    result = generate(project, pattern)

    assert result.returncode == 0, result.stderr
    assert tests.read_bytes() != original
    assert "def test_generated():" in tests.read_text(encoding="utf-8")
    assert "Traceback (most recent call last)" not in result.stderr
    for path in files:
        assert path.read_bytes() == b"leave this file alone"


@pytest.mark.parametrize("check", [False, True], ids=["generate", "check"])
def test_missing_required_partial_fails_and_preserves_tests(project, check):
    tests = add_exercise(project, "working", "missing-partial.j2")
    original = tests.read_bytes()

    result = generate(project, "working", *(["--check"] if check else []))

    assert result.returncode == 1
    assert "working: required template required_helpers.j2 not found" in result.stderr
    assert "Traceback (most recent call last)" not in result.stderr
    assert tests.read_bytes() == original
    assert not list((project / "renders").iterdir())


@pytest.mark.parametrize("check", [False, True], ids=["generate", "check"])
def test_missing_exercise_template_keeps_existing_skip_behavior(project, check):
    tests = add_exercise(project, "working", "valid.j2")
    original = tests.read_bytes()
    (tests.parent / ".meta" / "template.j2").unlink()

    result = generate(project, "working", "--verbose", *(["--check"] if check else []))

    assert result.returncode == 0, result.stderr
    assert "working: no template found; skipping" in result.stderr
    assert tests.read_bytes() == original
