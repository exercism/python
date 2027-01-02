# Repository Guidance

This repository contains the Exercism Python track's exercises, concepts, documentation, and test-generation tooling.
The Python test runner is maintained in a separate repository.

## Start Here

Read [CONTRIBUTING.md][contributing] and the guide relevant to your change:

- [Test generation][generator] covers templates, data sources, shared macros, and generation commands.
- [Track compatibility notes][track-deviations] document intentional Python-specific APIs and test behavior.
- [Markdown checks][markdown] explain formatting, tooling, and the currently reviewed lint scope.

Keep changes focused and preserve unrelated local edits.

## Exercise and Template Changes

- Preserve existing APIs, argument order, expected values, assertion types, exception types, and error messages during cleanup.
- Treat stronger assertions and new test cases as behavior changes, separate from mechanical cleanup, because they can invalidate existing student solutions.
- Read the exercise's existing tests, local data, and compatibility notes before changing its template.
- Prefer the shared helpers in `config/generator_macros.j2` when their behavior fits the exercise.
- Use `python_literal` to serialize supported Python values rather than placing quotes around template expressions.
- Prefer Jinja dot notation for ordinary data fields, keeping bracket notation for computed keys, indexes, or names that collide with attributes.
- Change whitespace-control markers deliberately and inspect the rendered Python when adjusting them.
- Document intentional track-specific adaptations near the relevant template logic.

Canonical practice-exercise data and prose originate in `problem-specifications`.
Change their source rather than editing generated copies alone.
Python-specific instruction appends and local test data remain in this repository.
The local data filenames are `.meta/additional-test-cases.json` and `.meta/track-only-test-data.json`.

## Checks

Run commands from the repository root using the dependencies declared for the relevant tooling.
Use the Python and Black versions required by CI when checking generated tests.
Replace `binary-search` and the specifications path below with the exercise and checkout you are working on.

```sh
python bin/generate_tests.py binary-search --spec-path ../problem-specifications
python bin/generate_tests.py binary-search --spec-path ../problem-specifications --check --verbose
python bin/test_exercises.py --runner pytest binary-search
```

The exercise test script runs against the example or exemplar in a temporary directory.
Review the generated diff as well as the test results: Black checks formatting and parsing, and passing an example does not prove that existing assertions were preserved.
Use `--keep-rendered` when you need to inspect Python before Black formats it.

For changes to the generator, template-input preflight, supporting modules, shared macros, or their fixtures, also run:

```sh
python -m pytest -q tests/test_generate_tests.py tests/test_template_status.py
```

These focused generator checks are manual and do not run automatically in CI.

For Markdown changes, run:

```sh
pre-commit run --all-files
```

Markdown formatting checks use the reviewed files in `.markdownlint-cli2.yaml`.
Python-example checks use the separate file list in `config/markdown-code.json` and require Python 3.15.
Run `python3 bin/check_markdown_code.py` for those checks alone.
Most code blocks need no annotations; read the Markdown guide before marking plain setup for execution or skipping intentional fragments.
Add reviewed documents to the appropriate scope lists when creating or updating exercises.
Follow the Markdown guide for setup, exclusions, and Exercism admonition handling.
Write one sentence per source line and keep reference definitions at the bottom, alphabetized by label, except where admonitions require local definitions.

## Configuration

**Never run Configlet format on the track's root `config.json`.**
Its deliberate ordering must be preserved.
Keep exercise-scoped formatting scoped to the intended exercise.
When editing exercise metadata, check it against the existing repository conventions and run the applicable Configlet validation.

[contributing]: CONTRIBUTING.md
[generator]: docs/GENERATOR.md
[markdown]: docs/MARKDOWN.md
[track-deviations]: docs/TRACK-DEVIATIONS.md
