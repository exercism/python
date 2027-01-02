"""Select documentation and exercise CI from the complete Git change."""

import os
from pathlib import Path
import subprocess

# These tools currently check documentation only. Update this policy when adding
# a hook that checks code, or another documentation checker with its own files.
DOCUMENTATION_TOOLING = {
    ".markdownlint-cli2.yaml",
    ".pre-commit-config.yaml",
    "requirements-markdown.txt",
    "config/markdown-code.json",
    "bin/check_markdown_code.py",
    "tests/test_markdown_code.py",
}


def classify(paths):
    exercise_checks = markdown_checks = False
    for path in paths:
        if (
            path.endswith(".md")
            or path in DOCUMENTATION_TOOLING
            or path.startswith("tests/markdown-code-examples/")
        ):
            markdown_checks = True
        # CI and track configuration can change what either suite checks.
        elif path.startswith(".github/") or path == "config.json":
            exercise_checks = markdown_checks = True
        else:
            # Unknown paths are conservative: run the full exercise suite.
            exercise_checks = True
    return exercise_checks, markdown_checks


def required_checks(event, base):
    # No trustworthy comparison means a full run, including an empty diff.
    if event not in {"pull_request", "push"} or not base or not base.strip("0"):
        return True, True

    exists = subprocess.run(
        ["git", "cat-file", "-e", f"{base}^{{commit}}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if exists.returncode:
        # Multi-commit pushes can put the old tip outside checkout's depth of 2.
        subprocess.run(
            ["git", "fetch", "--no-tags", "--depth=1", "origin", base], check=True
        )
    # Both paths of a rename matter. NUL separation also handles unusual names.
    # Compare against the supplied base: the PR checkout is GitHub's merge commit.
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", "--no-renames", "-z", base, "HEAD"]
    )
    paths = [os.fsdecode(path) for path in changed.split(b"\0") if path]
    return classify(paths) if paths else (True, True)


def main():
    exercise, markdown = required_checks(
        os.environ.get("EVENT_NAME", ""), os.environ.get("BASE_SHA", "")
    )
    # Publish only after Git succeeds. Fetch/diff failures must never emit skips.
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        output.write(f"exercise_checks={str(exercise).lower()}\n")
        output.write(f"markdown_checks={str(markdown).lower()}\n")


if __name__ == "__main__":
    main()
