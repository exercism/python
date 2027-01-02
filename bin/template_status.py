#!/usr/bin/env python3
"""Check required template inputs for active/beta practice exercises.

Rendering and test execution belong to the required generator and runner checks.
This preflight does not generate files, execute tests, or fetch specifications.
"""

import argparse
from fnmatch import fnmatch
import logging
from pathlib import Path

from data import Config, ExerciseInfo, ExerciseStatus

DEFAULT_SPEC_LOCATION = Path(".problem-specifications")

logging.basicConfig(format="%(levelname)s:%(message)s")
logger = logging.getLogger("template-status")


def missing_inputs(exercise: ExerciseInfo, spec_path: Path) -> list[str]:
    """Match the generator's canonical-first, track-only fallback policy."""
    missing = []
    if not exercise.template_path.is_file():
        missing.append(f"missing template: {exercise.template_path}")

    canonical = spec_path / "exercises" / exercise.slug / "canonical-data.json"
    local = exercise.meta_dir / "track-only-test-data.json"
    selection = exercise.meta_dir / "tests.toml"
    if canonical.is_file():
        if not selection.is_file():
            missing.append(f"canonical data requires case selections: {selection}")
    elif not local.is_file():
        missing.append(f"missing test data: expected {canonical} or {local}")
    return missing


def check_templates(
    config: Config, spec_path: Path, pattern: str, stop_on_failure: bool = False
) -> bool:
    # Use track configuration, not the filesystem glob: deleted exercise
    # directories must fail, while concepts, WIP, and deprecated exercises are
    # outside the same active/beta scope used by the exercise test script.
    exercises = [
        exercise
        for exercise in config.exercises.practice
        if exercise.status in {ExerciseStatus.Active, ExerciseStatus.Beta}
        and fnmatch(exercise.slug, pattern)
    ]
    if not exercises:
        logger.error("no active/beta practice exercises match %r", pattern)
        return False

    passed = True
    for exercise in exercises:
        errors = missing_inputs(exercise, spec_path)
        for error in errors:
            logger.error("%s: %s", exercise.slug, error)
        if errors:
            passed = False
            if stop_on_failure:
                break
        else:
            logger.info("%s: template inputs present", exercise.slug)
    if passed:
        logger.info("checked %d active/beta practice exercises", len(exercises))
    return passed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise_pattern", nargs="?", default="*", metavar="EXERCISE")
    parser.add_argument("-v", "--verbose", action="count", default=0)
    parser.add_argument("-q", "--quiet", action="store_true")
    parser.add_argument("--stop-on-failure", action="store_true")
    parser.add_argument(
        "-p",
        "--spec-path",
        type=Path,
        default=DEFAULT_SPEC_LOCATION,
        help="path to an existing problem-specifications checkout",
    )
    opts = parser.parse_args()
    level = logging.WARNING
    if opts.quiet:
        level = logging.CRITICAL
    elif opts.verbose > 1:
        level = logging.DEBUG
    elif opts.verbose:
        level = logging.INFO
    logger.setLevel(level)
    if not opts.spec_path.is_dir():
        logger.error("specifications directory not found: %s", opts.spec_path)
        return 1
    passed = check_templates(
        Config.load(), opts.spec_path, opts.exercise_pattern, opts.stop_on_failure
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
