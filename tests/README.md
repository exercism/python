# Generator Diagnostics Tests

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
