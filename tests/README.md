# Tooling Regression Tests

## Generator Diagnostics

Run these checks from the repository root with the dependencies in `requirements-generator.txt` installed:

```sh
python -m pytest -q tests/test_generate_tests.py
```

Run these checks before submitting any change to the generator, its supporting modules, shared macros, or these fixtures.
They are not an automatic CI step; normal exercise generation and validation checks remain in CI.

These are command-line regression tests using real Jinja rendering and Black, not tests of exercise solutions.

Exercise selection checks also cover both the default glob and an explicit `*`, confirming that ordinary files and `.DS_Store` entries are ignored and left untouched.
Each case creates a temporary project with a local data source, so no problem-specifications clone or network access is required.
The malformed and valid templates, data, and existing-test sentinel are physical files in `generator-examples`.
The malformed template is intentionally invalid Python after rendering.

The checks cover generation and `--check`, default and `--keep-rendered` behavior, raw-file diagnostics, unchanged committed tests after failures, ordinary formatting and cleanup, check mismatches, and batch continuation versus `--stop-on-failure`.

The valid fixture includes Unicode and deliberately unformatted spacing so the retained raw copy can be distinguished from Black's output.
Debug files and Black's cache are redirected into each temporary project.
No actual exercise templates, examples, or tests are rewritten by these checks.
Missing imported template dependencies fail generation and `--check` while preserving committed tests.
A separate regression retains the generator's legacy skip behavior for exercises with no main template.
The required preflight prevents that behavior from hiding missing inputs for active or beta practice exercises in CI.

## Template Input Preflight

Run these checks before changing `bin/template_status.py` or its required-input policy:

```sh
python -m pytest -q tests/test_template_status.py
```

The physical fixtures in `template-status-examples` define a canonical exercise, a track-only beta exercise, and excluded deprecated, WIP, and concept entries.
The tests create temporary projects and invoke the actual command-line script.
They cover missing templates, missing data, missing canonical selections, deleted exercise directories, unmatched patterns, and stop-on-failure reporting.
When canonical data exists, `.meta/tests.toml` is required even if `.meta/track-only-test-data.json` is also present.
When the generator uses track-only data, `.meta/tests.toml` can be omitted.

A successful run also works with an empty executable search path and leaves all fixture files untouched, guarding against reintroducing generation, test execution, downloads, or file rewriting.
Integration checks prove that the separate generator still rejects malformed templates and data after the presence check passes.
These regressions are an explicit local check, not another automatically installed test suite in CI.
CI runs the preflight itself before the existing required generation and exercise checks.

## Markdown Python Examples

Run the physical-fixture CLI checks before changing `bin/check_markdown_code.py`, its configuration, or its hook routing:

```sh
python3 -m pytest -q tests/test_markdown_code.py
python3 -m unittest discover -s tests -p test_ci_routing.py -v
```

The documents in `markdown-code-examples` include passing transcripts, incorrect output, malformed prompts, intentional exceptions, invalid syntax, and explicit setup or skip markers.
Each test runs the real checker against a temporary `allowlist` and copied Markdown files.
The syntax-only fixture would create a sentinel file and call an unavailable service if it were accidentally executed; the regression confirms that it does neither.
Other checks verify shared state within a document, globals used by earlier setup functions, isolation between documents, Unicode output, nested fences, source-line diagnostics, and timeout handling.
Fence fixtures also reject formatter-converted backtick admonitions and mismatched closing fences while accepting ordinary Python blocks with either tilde or backtick fences.
Closing fences longer than their openers are accepted; shorter closings, including an incomplete two-backtick closing, leave the fence unclosed and fail.
Explicit file selection cannot expand the reviewed scope.
The check fails if any selected Markdown file listed in the configuration is missing.

These fixtures deliberately include invalid documents and are not part of the live documentation `allowlist`.
The focused regressions run locally when the tooling changes; CI uses the same contributor hook to check the reviewed real documents.
See the [Markdown guide][markdown-guide] for the author-facing rules and copyable annotations.

## CI Routing

Run these checks before changing `.github/scripts/detect_checks.py` or the CI routing policy:

```sh
python -m unittest discover -s tests -p test_ci_routing.py -v
```

These focused checks run locally, rather than adding another test suite to every exercise PR.
They require Python and Git, with no additional packages or network access.
Each check uses temporary Git repositories to exercise real diffs, including deleted files, renames, an advanced PR base, and a shallow checkout of a multi-commit push.
An unavailable comparison commit must fail without publishing skip outputs.

The workflow selects documentation checks for Markdown and the explicitly listed Markdown tooling files.
Other changes select full exercise checks, with CI infrastructure and the root track configuration selecting both suites.
Mixed changes select both suites too.
If a new documentation checker introduces Python scripts or other non-Markdown files, add its paths to the documentation-tooling policy and extend these checks.
If a pre-commit hook begins checking code, update the routing policy accordingly.

Required exercise checks run in housekeeping before the Python-version matrix starts.
Local composite actions under `.github/actions` group the existing commands behind one condition per suite.
Every eligible exercise runs on each version, except for that exact version's exclusions in `.github/workflows/skip-versions-check-config.json`.
The required template-input preflight precedes generation and exercise execution in housekeeping.
The former advisory report no longer repeats generation and test execution.

[markdown-guide]: ../docs/MARKDOWN.md
