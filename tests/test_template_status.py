"""Regression tests for the required template-input preflight.

Each test builds a temporary project from tests/template-status-examples and
invokes bin/template_status.py against local canonical or track-only data.
The fixtures cover active/beta practice exercises and excluded deprecated,
WIP, and concept entries. Missing templates, data, and canonical tests.toml
selections must fail clearly rather than silently skipping an exercise.

The preflight only checks required inputs. Tests confirm it leaves files
untouched and needs no external executables. Separate generator integration
checks show that present inputs can still fail rendering or data validation.

Run from the repository root with requirements-generator.txt installed:
    python -m pytest -q tests/test_template_status.py
CI runs the preflight itself, while these regression tests are run manually.
"""

import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).parent / "template-status-examples"
GENERATOR_FIXTURES = Path(__file__).parent / "generator-examples"


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "template inputs"
    (root / "bin").mkdir(parents=True)
    for name in ("template_status.py", "generate_tests.py", "data.py", "githelp.py"):
        shutil.copyfile(ROOT / "bin" / name, root / "bin" / name)
    shutil.copyfile(FIXTURES / "config.json", root / "config.json")
    (root / "config").mkdir()
    shutil.copyfile(
        ROOT / "config/generator_macros.j2", root / "config/generator_macros.j2"
    )
    for slug in ("canonical", "local"):
        exercise = root / "exercises/practice" / slug
        meta = exercise / ".meta"
        meta.mkdir(parents=True)
        shutil.copyfile(GENERATOR_FIXTURES / "valid.j2", meta / "template.j2")
        shutil.copyfile(
            GENERATOR_FIXTURES / "existing.py", exercise / f"{slug}_test.py"
        )
    canonical = root / "specs/exercises/canonical"
    canonical.mkdir(parents=True)
    shutil.copyfile(FIXTURES / "canonical-data.json", canonical / "canonical-data.json")
    shutil.copyfile(
        FIXTURES / "tests.toml", root / "exercises/practice/canonical/.meta/tests.toml"
    )
    shutil.copyfile(
        GENERATOR_FIXTURES / "data.json",
        root / "exercises/practice/local/.meta/track-only-test-data.json",
    )
    return root


def run(project, script, *arguments, path=None):
    env = dict(
        os.environ,
        PYTHONDONTWRITEBYTECODE="1",
        BLACK_CACHE_DIR=str(project / "black-cache"),
    )
    if path is not None:
        env["PATH"] = path
    return subprocess.run(
        [sys.executable, f"bin/{script}.py", "--spec-path", "specs", *arguments],
        cwd=project,
        env=env,
        text=True,
        capture_output=True,
    )


def snapshot(project):
    return {
        str(path.relative_to(project)): path.read_bytes()
        for path in project.rglob("*")
        if path.is_file()
    }


def test_coverage_is_read_only_and_needs_no_external_tools(project):
    before = snapshot(project)

    result = run(project, "template_status", "--verbose", path="")

    assert result.returncode == 0, result.stderr
    assert "checked 2 active/beta practice exercises" in result.stderr
    assert snapshot(project) == before
    # Deprecated, WIP, and concept fixture entries have no directories at all.
    assert "retired:" not in result.stderr
    assert "unfinished:" not in result.stderr
    assert "intro:" not in result.stderr


@pytest.mark.parametrize(
    "relative, message",
    [
        (
            "exercises/practice/canonical/.meta/template.j2",
            "canonical: missing template:",
        ),
        ("exercises/practice/local/.meta/template.j2", "local: missing template:"),
        (
            "exercises/practice/canonical/.meta/tests.toml",
            "canonical: canonical data requires case selections:",
        ),
        (
            "exercises/practice/local/.meta/track-only-test-data.json",
            "local: missing test data:",
        ),
        (
            "specs/exercises/canonical/canonical-data.json",
            "canonical: missing test data:",
        ),
        ("exercises/practice/canonical", "canonical: missing template:"),
    ],
)
def test_missing_required_input_fails_without_writing(project, relative, message):
    target = project / relative
    if target.is_dir():
        shutil.rmtree(target)
    else:
        target.unlink()
    before = snapshot(project)

    result = run(project, "template_status")

    assert result.returncode == 1
    assert message in result.stderr
    assert snapshot(project) == before


def test_canonical_data_never_bypasses_missing_selections(project):
    meta = project / "exercises/practice/canonical/.meta"
    shutil.copyfile(
        GENERATOR_FIXTURES / "data.json", meta / "track-only-test-data.json"
    )
    (meta / "tests.toml").unlink()

    result = run(project, "template_status")

    assert result.returncode == 1
    assert "canonical data requires case selections" in result.stderr


@pytest.mark.parametrize(
    "pattern, expected", [("loc*", 0), ("absent", 1), ("retired", 1)]
)
def test_selection_uses_configured_active_practice_exercises(
    project, pattern, expected
):
    result = run(project, "template_status", pattern, "--verbose")

    assert result.returncode == expected, result.stderr
    if expected == 0:
        assert "checked 1 active/beta practice exercises" in result.stderr
    else:
        assert "no active/beta practice exercises match" in result.stderr


def test_missing_specs_directory_fails_instead_of_fetching(project):
    shutil.rmtree(project / "specs")

    result = run(project, "template_status", path="")

    assert result.returncode == 1
    assert "specifications directory not found" in result.stderr
    assert not (project / "specs").exists()


@pytest.mark.parametrize("stop", [False, True], ids=["all-failures", "stop-on-failure"])
def test_reports_missing_inputs_and_honors_stop_option(project, stop):
    for slug in ("canonical", "local"):
        (project / f"exercises/practice/{slug}/.meta/template.j2").unlink()

    result = run(project, "template_status", *(["--stop-on-failure"] if stop else []))

    assert result.returncode == 1
    assert "canonical: missing template:" in result.stderr
    assert ("local: missing template:" in result.stderr) == (not stop)


@pytest.mark.parametrize("broken", ["template", "data"])
def test_required_generation_still_rejects_invalid_inputs(project, broken):
    generated = run(project, "generate_tests")
    assert generated.returncode == 0, generated.stderr
    assert run(project, "generate_tests", "--check").returncode == 0
    if broken == "template":
        shutil.copyfile(
            GENERATOR_FIXTURES / "invalid.j2",
            project / "exercises/practice/local/.meta/template.j2",
        )
    else:
        (
            project / "exercises/practice/local/.meta/track-only-test-data.json"
        ).write_text("{")
    before = snapshot(project)

    assert run(project, "template_status").returncode == 0  # Presence, not rendering.
    result = run(project, "generate_tests", "--check")

    assert result.returncode == 1
    assert "local:" in result.stderr
    # Formatter debug artifacts live outside the exercise directories.
    assert {
        name: content
        for name, content in snapshot(project).items()
        if name.startswith("exercises/")
    } == {
        name: content
        for name, content in before.items()
        if name.startswith("exercises/")
    }
