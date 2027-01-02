# Exercism Python Track Test Generator

The Python track uses [Jinja][Jinja Documentation] templates to generate Python tests from Exercism's [canonical data][canonical data].
The shared helpers live in [config/generator_macros.j2][macros].
Start with the [complete template][section-a-complete-simple-template], then use the [helper chooser][section-choosing-a-helper] when an exercise needs something different.
Check the [Python track compatibility notes][track-deviations] before replacing exercise-specific API mappings or error assertions.

## Contents

- [Generating and checking tests][section-generating-and-checking-tests]
- [Template data][section-template-data]
- [Dot notation and formatting][section-dot-notation-and-formatting]
- [A complete simple template][section-a-complete-simple-template]
- [Choosing a helper][section-choosing-a-helper]
- [Function calls with simple_path][section-function-calls-with-simple_path]
- [Success and error cases together][section-success-and-error-cases-together]
- [Nested and additional cases][section-nested-and-additional-cases]
- [Python literals][section-python-literals]
- [Imports and other helpers][section-imports-and-other-helpers]
- [Whitespace and troubleshooting][section-whitespace-and-troubleshooting]
- [Learning Jinja][section-learning-jinja]

## Generating and checking tests

Run the generator from the root of the Python track repository, using a Python environment with the dependencies in `requirements-generator.txt` installed.
Use the Python and Black versions required by the track's CI when checking generated output.
The generator needs a local copy of [problem-specifications][problem-specifications]; supply its path with `--spec-path`.

```sh
python bin/generate_tests.py binary-search --spec-path ../problem-specifications
```

This renders `exercises/practice/binary-search/.meta/template.j2`, formats the result with Black, and replaces `binary_search_test.py`.
Make sure to review the generated diff and run the generated tests against the exercise example solution.
Formatting verifies that the generated Python parses - but it cannot tell whether the template preserved the exercise's API or assertions.
For cleanup of an existing template, you need to make sure that method names, argument order, expected values, exception types, and messages are preserved unless changing tests is the purpose of the PR.
Please document intentional Python-track differences in a Jinja comment near the relevant rendering logic.

After regenerating, check that the template and committed test file agree without rewriting the file:

```sh
python bin/generate_tests.py binary-search --spec-path ../problem-specifications --check --verbose
```

Use `python bin/generate_tests.py --help` for all available options.
The exercise argument also accepts a quoted glob, such as `'[a-z]*'` for all practice exercise directories.

### Required CI Checks

CI validates templates and tests in three stages:

1. `bin/template_status.py` checks that every active or beta practice exercise registered in `config.json` has its main template and required data.
2. `bin/generate_tests.py --check` renders and formats the tests, then compares them with the committed files.
3. The production runner and Python-version matrix execute the matching committed tests against the example or exemplar solutions.

Once generation matches, executing the committed tests also verifies the generated code.
A second regeneration and test run is unnecessary.
The old advisory template-status report has therefore become a required, read-only input preflight.

Run that preflight locally with an existing specifications checkout:

```sh
python bin/template_status.py --spec-path ../problem-specifications --verbose
```

An optional exercise-name glob limits the check, for example `binary-search` or `'b*'`.
The preflight excludes concept, WIP, and deprecated exercises, and fails if no active or beta practice exercises match.
It uses track configuration rather than existing directories so deleting an exercise directory cannot hide missing inputs.
Canonical exercises require `.meta/tests.toml`; when canonical data is absent, `.meta/track-only-test-data.json` is required instead.
Track-only exercises can omit `.meta/tests.toml`.
Without that file, the generator includes every case in `.meta/track-only-test-data.json`.
The preflight reports missing inputs without fetching specifications, rendering templates, modifying files, or executing tests.
Malformed data, template errors, missing dependencies, and stale generated files remain failures in the required generation check.

### Checking Generator Changes

Before submitting any change to the generator, its supporting modules, shared macros, or generator test fixtures, run:

```sh
python -m pytest -q tests/test_generate_tests.py tests/test_template_status.py
```

These focused regression checks are run explicitly rather than automatically in CI.
They use temporary fixture projects and do not rewrite real exercise files.
See the [generator diagnostics test guide][generator-test-guide] for details.

### Inspecting Rendered Python

Use `--keep-rendered` to save a separate, unformatted copy of the rendered Python before Black runs:

```sh
python bin/generate_tests.py meetup --spec-path ../problem-specifications --check --keep-rendered
```

The generator prints the raw file's full path, including when formatting and checking succeed.
The raw copy is a temporary `.raw.py` file outside the exercise directory, so it does not replace the committed tests.
Open that file in your editor to inspect indentation and whitespace before formatting.
Without `--check`, successful generation still replaces the exercise test file with Black's formatted output.

When Black fails, the generator preserves the unformatted render even without `--keep-rendered`.
For syntax and indentation errors, Black's own diagnostic identifies the rendered Python line and column; the generator then names the exercise, formatter exit status, and retained file:

```text
ERROR:generator:meetup: Black failed (exit status 123); unformatted rendered Python kept at /tmp/meetup-example.py
```

That path is an example; use the actual path printed by your run.
The line numbers refer to the rendered Python, not the Jinja template.
The committed exercise tests remain untouched, and the command exits unsuccessfully without a subprocess traceback.
For a batch, other exercises continue unless `--stop-on-failure` is set.
A successful render that differs from the committed tests still fails `--check`; use `--keep-rendered` if you also want its raw copy.

Temporary files can be removed by operating-system cleanup.
Copy a render elsewhere if you need to retain it, and delete debug copies when you are finished.

## Template data

The generator selects canonical cases using each exercise's `.meta/tests.toml` and makes these values available to the template:

| Name | Meaning |
| --- | --- |
| `exercise` | The exercise slug, such as `binary-search`. |
| `version` | The canonical data version, when supplied by the data source. |
| `cases` | Selected cases, which may contain nested groups with their own `cases` lists. |
| `additional_cases` | Cases from `.meta/additional-test-cases.json`, or an empty list. |
| `has_error_case` | Whether any selected or additional case expects an error. |
| `properties` | Property names from the selected primary cases, for default imports. |

For track-only exercises without canonical data, the generator reads `.meta/track-only-test-data.json`.
If `.meta/tests.toml` is absent for a track-only exercise, all local cases are included.
Both local JSON files use an object with a `cases` list, following the canonical data structure.
Read the exercise's data and existing Python tests carefully before choosing a helper.

## Dot notation and formatting

Spaces inside Jinja expressions are for readability: `{{ case.description | to_snake }}`.
**Spaces outside the delimiters become part of the generated Python.**
Use `{# ... #}` for notes to template maintainers and Python `# ...` comments for notes that should appear in generated tests.

Prefer dot notation for ordinary fixed field names, such as `case.input.phrase` - it makes templates much easier to scan and read.
Keep bracket notation for dynamic keys, keys with punctuation, or names that collide with dictionary attributes (_items, keys, values, etc.) or methods.
For example, `case.input[name]` uses a dynamic key, and `data["items"]` accesses a field that would otherwise collide with `dict.items`.
Use membership or defined-ness checks for optional fields rather than truthiness when `0`, `False`, or an empty collection is meaningful:

```jinja2
{% if "amount" in operation %}
{{ operation.amount | python_literal }}
{% endif %}
```

## A complete simple template

Use this structure when each case calls a function with the `array` and `value` inputs and compares the result with `assertEqual`:

```jinja2
{%- import "generator_macros.j2" as macros with context -%}
{{ macros.canonical_ref() }}

{{ macros.header() }}

{% macro test_case(case) -%}
    {{ macros.simple_path(case, ["array", "value"]) }}
{%- endmacro %}

class {{ exercise | camel_case }}Test(unittest.TestCase):
{{ macros.test_cases(cases, test_case, additional_cases) }}
```

`with context` gives the imported helpers access to generator values such as `exercise` and `properties`.
`test_case` renders one leaf case; `test_cases` handles the loops and nested groups.
The call to `test_cases` starts at the left margin because the helper supplies the class-body indentation.
For an exercise with error cases, use the [combined example][section-success-and-error-cases-together] below.

## Choosing a helper

| Helper | What it emits | Where to use it |
| --- | --- | --- |
| `canonical_ref()` | Source and generation-date comments. | At the top of the file. |
| `header(imports=[], ignore=[])` | `unittest` and solution imports. | Before the test class. |
| `simple_path(case, input_names, assert_is=false)` | One complete test method, including `def`. | Inside the exercise's `test_case` renderer. |
| `assert_error(case, invocation, exception="ValueError", message=none)` | An assertion block, without a test method. | Inside a method you define. |
| `test_cases(cases, render_case, additional_cases=[], group_comments=false)` | Calls to your renderer for every leaf case, with optional comments. | Immediately below the test class declaration. |

Keep exercise-specific setup, object methods, transformations, and unusual assertions in the exercise template.
Shared helpers can still handle the imports, error assertions, or case iteration around that custom code.

## Function calls with simple_path

The `simple_path` macro builds the function name from `case.property | to_snake` and the method name from `case.description | to_snake`.
It reads each name in `input_names` from `case.input` and passes those values as positional arguments in the order listed.
Arguments and the expected result use the `python_literal` filter, including nested lists and dictionaries.

```jinja2
{{ macros.simple_path(case, ["coins", "target"]) }}
```

This emits a whole method comparing the result of the case's function called with `coins` followed by `target`.
Do not add another `def` around it.
For a function with no arguments, pass `[]`.
If different cases call different signatures, choose the appropriate argument list inside `test_case`.

To use `assertIs()` rather than `assertEqual()`, pass the optional flag:

```jinja2
{{ macros.simple_path(case, ["year"], assert_is=true) }}
```

For Boolean results, identity assertions distinguish `True` and `False` from equal values such as `1` and `0`.
Choose the assertion that matches existing tests.

### Adapting Input, Expected Values, or Property Names

Read `dict(case, expected=...)` as "copy this case, replacing its `expected` field."
Fields not named in the override carry over unchanged.
The original case is not modified; nested values are shared rather than deeply copied.

`simple_path` handles nested lists and dictionaries as values, but compares against the whole `case.expected` value.
When canonical data wraps the expected result in an object, replace that field in the copy:

```jinja2
{{ macros.simple_path(dict(case, expected=case.expected.sequence), ["start", "prisms"]) }}
```

This extracts Prism's expected sequence without changing its inputs or property.
The same copy-and-replace pattern works for `input` and `property`.

`simple_path` reads top-level input fields; it does not interpret dotted field paths.
When **all** arguments belong to a nested object, pass a copy of the case with that object as its input:

```jinja2
{{ macros.simple_path(dict(case, input=case.input.cage), ["sum", "size", "exclude"]) }}
```

This is the pattern used by [Killer Sudoku Helper][killer-sudoku-template].
The original test case remains unchanged.

Changing imports does not change the function name used by `simple_path`.
For example, Line Up uses the canonical property `format`, but the Python API is `line_up`:

```jinja2
{# Compatibility: canonical "format" maps to the Python API line_up(). #}
{{ macros.simple_path(dict(case, property="line_up"), ["name", "number"]) }} # <-- line_up needed to be passed explicitly.
```

The [Line Up template][line-up-template] also imports `line_up` explicitly.
Use custom rendering when a call needs keyword arguments, constructors, methods, or more involved transformations.

## Success and error cases together

The `assert_error` macro needs a Python invocation to execute, not a complete method or a renderer macro itself.
A small local `test_call(case)` macro can produce that invocation.
This complete [Binary Search pattern][binary-search-template] uses `simple_path` for successful cases and defines a method around `assert_error` for errors:

```jinja2
{%- import "generator_macros.j2" as macros with context -%}
{{ macros.canonical_ref() }}

{{ macros.header() }}

{% macro test_call(case) -%}
{{ case.property | to_snake }}({{ case.input.array | python_literal }}, {{ case.input.value | python_literal }})
{%- endmacro %}

{% macro test_case(case) -%}
{%- if case is error_case -%}
    def test_{{ case.description | to_snake }}(self):
        {{ macros.assert_error(case, test_call(case)) | indent(8) }}
{%- else -%}
    {{ macros.simple_path(case, ["array", "value"]) }}
{%- endif %}
{%- endmacro %}

class {{ exercise | camel_case }}Test(unittest.TestCase):
{{ macros.test_cases(cases, test_case, additional_cases) }}
```

`case is error_case` is a custom Jinja **test** registered by the generator, rather than a filter.
It checks whether `case.expected` is a dictionary containing an `error` key.
Put the condition inside `test_case`, where a particular leaf `case` is available.

By default, the `assert_error` macro catches `ValueError`, checks its exact type, and compares `err.exception.args[0]` with `case.expected.error` (_the error message_).
For a different exception, pass its Python name as a string:

```jinja2
{{ macros.assert_error(case, test_call(case), exception="IndexError") | indent(8) }}
```

Import custom exception classes through `header` when needed.
The exception argument is emitted as Python code; use a name controlled by the template.

To preserve an established track-specific error message, use an explicit "message" override:

```jinja2
{{ macros.assert_error(case, test_call(case), message="Strands must be of equal length.") | indent(8) }}
```

This [Hamming example][hamming-template] has capitalization and punctuation that differ from canonical data.
The override still uses exact equality and leaves the exception-type assertion intact.
An empty string is also a valid override.
The default `none` means to use the canonical message; **it does not request an expected Python `None` value.**

Put any per-case setup before `assert_error` in the method.
Keep custom assertions when the established tests use different semantics, such as checking `str(err.exception.args[0])` or accepting any nonempty message.
Bowling and Two Bucket deliberately keep local checks for compatibility with existing solutions.
However, any error cases for new exercises should use the error messages from canonical data, and check solutions for those error messages.

## Nested and additional cases

The `test_cases` macro recursively visits nested `cases` lists in data order and calls your renderer only for leaf cases.
There is no need for separate `supercase`, `subcase`, or `subsubcase` loops when leaf rendering is the same.
Pass `additional_cases` as the third argument to render track-specific cases after canonical ones:

```jinja2
{{ macros.test_cases(cases, test_case, additional_cases) }}
```

The helper adds `# Additional tests for this track` once when the additional list is nonempty.
Omit the third argument when the exercise has no additional cases to render.

Group descriptions are omitted by default.
To add them as comments, including nested and additional groups, opt in:

```jinja2
{{ macros.test_cases(cases, test_case, additional_cases, group_comments=true) }}
```

This option adds **_comments_**, not group prefixes to method names.
The renderer receives only the leaf case, without its parent group.
Keep local group-handling logic (_if the test names depend on a group description_) or if repeated leaf descriptions would create duplicate method names.
For example, [Kindergarten Garden][garden-template] preserves the outer group name while using the shared walker for its nested cases.

## Python literals

Use the `python_literal` filter for data inserted into Python source code:

```jinja2
phrase = {{ case.input.phrase | python_literal }}
expected = {{ case.expected | python_literal }}
```

The filter uses Python's `__repr__()` to serialize JSON-derived strings, numbers, booleans, nulls, lists, and dictionaries.
It handles quotes, backslashes, and newlines, including those in nested data.
Do not put extra quotes around the expression, or they will render twice.
`simple_path` and `assert_error` already serialize their data values this way.
Use supported JSON values with finite numbers - arbitrary Python objects and nonfinite floats are outside the intended input contract.

Serialization preserves the supplied types, but it does not perform exercise-specific conversions.
[ETL][etl-template], for example, requires integer score keys even though JSON object keys are strings, so its template must still convert those keys to an `int`.
Code expressions and identifiers also need custom rendering: a direction constant such as `NORTH` should be emitted as an identifier, while a string argument should use `python_literal`.
The [Robot Simulator template][robot-template] demonstrates both.

Other commonly used filters are `to_snake`, `camel_case`, and `regex_replace`.
The complete registration list is in [bin/generate_tests.py][generator].

## Imports and other helpers

The `canonical_ref()` macro emits the test data source and generation date, including the local source for track-only exercises.
`header()` imports `unittest` and, by default, the selected primary case property names converted to snake_case from the solution module.
Override the imported names when the Python API uses classes, aliases, or different function names:

```jinja2
{{ macros.header(["Clock"]) }}
```

To exclude particular canonical properties from the default imports, use `ignore`:

```jinja2
{{ macros.header(ignore=["scores"]) }}
```

An explicit nonempty import list replaces the default list; `ignore` applies to default property imports.
Neither option changes the calls rendered by your test methods.

The `empty_set(variable_name, values, class_name)` macro emits an assignment constructing an exercise-specific set class.
For empty values, it uses `ClassName()` to preserve testing of the default constructor.
See [Custom Set][custom-set-template] for its use.
The legacy `linebreak(text)` helper splits a particular colon-and-comma text format into adjacent string fragments; it is not a general Python serializer.
Use `python_literal` for ordinary data values.

## Whitespace and troubleshooting

The examples above use whitespace controls deliberately.
`{%-` removes whitespace before a tag, while `-%}` removes whitespace after it, including newlines and tabs.
Whitespace-control markers are intentionally asymmetric; do not add or remove hyphens just to make tags look balanced.
Each marker changes the rendered output, even when the edit looks cosmetic in the template.
Copy a working layout before adjusting these controls; removing a newline can inadvertently join two Python statements you don't intend to have joined.
Prefer preserving whitespace initially, then trim where the rendered Python needs it.

After changing whitespace controls, regenerate the exercise and compare its tests with the committed version.
Use `--keep-rendered` to inspect the Python before Black formats it, as described in [Generating and checking tests][section-generating-and-checking-tests].
Keep the `class` declaration at column zero and follow the indentation examples above; whitespace trimming can hide mistakes in the template's apparent layout.

Jinja's `indent(8)` indents **_subsequent_** lines, but leaves the first line alone by default.
In the error example, the eight spaces before `{{ macros.assert_error(...) }}` indent the **first line**, and `indent(8)` aligns the rest of the block.
A custom `test_case` should follow the examples' four-space method indentation and eight-space body indentation.

| Symptom | Check |
| --- | --- |
| Black reports an indentation or syntax error. | Open the preserved raw render at the reported line; check whether a whole method was placed inside another method, or whitespace trimming joined lines. |
| An input becomes `Undefined`. | Check the field name and whether that case has a different signature, such as a no-argument total case. |
| Generation reports `required template ... not found`. | Restore the imported or included helper template, or correct its loader path; a missing dependency fails generation and leaves committed tests untouched. |
| The generated call uses the canonical name instead of the Python API name. | Override the case property or render the call locally; changing imports alone is insufficient. |
| A zero or empty value disappears. | Check field presence rather than truthiness. |
| Expected types or error messages change. | Keep the exercise's conversion or compatibility override. |
| Tests disappear despite valid generated Python. | Check for duplicate method names after flattening groups. |

### Readable Generated Data

A short template should still produce readable student-facing tests.
For large inputs or expected results, use named variables and a short assertion instead of nesting all the data inside `simple_path`.
Black controls layout but cannot choose those meaningful divisions for you.

The [Prism template][prism-template] keeps one prism dictionary per line and groups long expected paths into rows of twelve IDs.
It uses Jinja's `batch(12)` filter to form those rows and limits `# fmt: off` / `# fmt: on` to the expected-list assignment:

```python
# fmt: off
expected = [
    43, 44, 66, 45, 52, 35, 49, 13, 3, 69, 46, 28,
    20, 11, 24, 38, 19, 42, 15, 10, 63, 25, 59, 1,
]
# fmt: on
self.assertEqual(find_sequence(start, prisms), expected)
```

Use formatting exceptions only where a deliberate data layout improves readability.
Check that regeneration preserves all inputs, expected values, and assertions; a layout cleanup should not strengthen or weaken the tests.

## Learning Jinja

The [Jinja documentation][Jinja Documentation] explains macros, filters, tests, lookups, and whitespace control.
For additional introductions, see the [Primer on Jinja Templating][Primer on Jinja Templating] and [Python Jinja tutorial][Python Jinja tutorial].

[Jinja Documentation]: https://jinja.palletsprojects.com/en/3.1.x/
[Primer on Jinja Templating]: https://realpython.com/primer-on-jinja-templating/
[Python Jinja tutorial]: http://zetcode.com/python/jinja/
[binary-search-template]: ../exercises/practice/binary-search/.meta/template.j2
[canonical data]: https://github.com/exercism/problem-specifications/tree/main/exercises
[custom-set-template]: ../exercises/practice/custom-set/.meta/template.j2
[etl-template]: ../exercises/practice/etl/.meta/template.j2
[garden-template]: ../exercises/practice/kindergarten-garden/.meta/template.j2
[generator-test-guide]: ../tests/README.md
[generator]: ../bin/generate_tests.py#L458
[hamming-template]: ../exercises/practice/hamming/.meta/template.j2
[killer-sudoku-template]: ../exercises/practice/killer-sudoku-helper/.meta/template.j2
[line-up-template]: ../exercises/practice/line-up/.meta/template.j2
[macros]: ../config/generator_macros.j2
[prism-template]: ../exercises/practice/prism/.meta/template.j2
[problem-specifications]: https://github.com/exercism/problem-specifications
[robot-template]: ../exercises/practice/robot-simulator/.meta/template.j2
[section-a-complete-simple-template]: #a-complete-simple-template
[section-choosing-a-helper]: #choosing-a-helper
[section-dot-notation-and-formatting]: #dot-notation-and-formatting
[section-function-calls-with-simple_path]: #function-calls-with-simple_path
[section-generating-and-checking-tests]: #generating-and-checking-tests
[section-imports-and-other-helpers]: #imports-and-other-helpers
[section-learning-jinja]: #learning-jinja
[section-nested-and-additional-cases]: #nested-and-additional-cases
[section-python-literals]: #python-literals
[section-success-and-error-cases-together]: #success-and-error-cases-together
[section-template-data]: #template-data
[section-whitespace-and-troubleshooting]: #whitespace-and-troubleshooting
[track-deviations]: TRACK-DEVIATIONS.md
