# Exercism Python Track Test Generator

The Python track uses a generator script and [Jinja2][Jinja2] templates for
creating test files from Exercism's  [canonical data][canonical data].


## Table of Contents

- [Script Usage](#script-usage)
- [Test Templates](#test-templates)
   - [Conventions](#conventions)
   - [Layout](#layout)
- [Overriding Imports](#overriding-imports)
- [Ignoring Properties](#ignoring-properties)
  - [Learning Jinja](#learning-jinja)
  - [Creating a templates](#creating-a-templates)


## Script Usage

Test generation requires a local copy of the [problem-specifications][problem-specifications] repository.
The script should be run from the root `python` directory, in order to correctly
access the exercises.

Run `bin/generate_tests.py --help` in the terminal for usage information.

For track-only exercises without canonical data, the generator reads `.meta/track-only-test-data.json`.
This file uses the same `cases` structure as `canonical-data.json`.
If `.meta/tests.toml` is absent, all local cases are included.


## Test Templates

Test templates support [Jinja2] syntax, and have the following context
variables available from the canonical data:
- `exercise`: The hyphenated name of the exercise (ex: `two-fer`)
- `version`: The canonical data version (ex. `1.2.0`)
- `cases`: A list of case objects or a list of `cases` lists. For exact
structure for the exercise you're working on, please consult
`canonical-data.json`
- `has_error_case`: Indicates if any test case expects an
error to be thrown (ex: `False`)
- `additional_cases`: similar structure to `cases`, but is populated from the exercise's `.meta/additional-test-cases.json` file if one exists (for an example, see `exercises/practice/word-count/.meta/additional-test-cases.json`)

Additionally, the following template filters are added for convenience:
- `to_snake`: Converts a string to snake_case (ex: `{{ "CamelCaseString" | to_snake }}` -> `camel_case_string`)
- `camel_case`: Converts a string to CamelCase (ex: `{{ "snake_case_string" | camel_case }}` -> `SnakeCaseString` )
- `error_case`: Checks if a test case expects an error to be thrown (ex: `{% for case in cases%}{% if case is error_case %}`)
- `python_literal`: Serializes JSON-derived values as Python literals using `repr`,
  preserving strings, numbers, booleans, nulls, lists, and dictionaries.
  Use it without surrounding quotes: `{{ case.input.phrase | python_literal }}`
  or `{{ case.expected | python_literal }}`. Quotes, backslashes, and newlines in
  strings are escaped automatically. Use this for data values, not Python
  identifiers or code fragments; arbitrary objects and nonfinite floats are not
  supported. For a direct usage example in a custom template, see
  `exercises/practice/robot-simulator/.meta/template.j2`, which serializes the
  instruction string passed to `robot.move` while keeping directions as Python
  identifiers.
- `regex_replace`: Regex string replacement (ex: `{{ "abc123" | regex_replace("\\d", "D") }}` -> `abcDDD`)


### Conventions

- General-use macros for highly repeated template structures are defined in `config/generator_macros.j2`.
  - These may be imported with the following:
  `{%- import "generator_macros.j2" as macros with context -%}`
- When canonical and track-specific cases use the same rendering logic, keep
  the exercise's `test_case(case)` macro and use `test_cases` for the loops:
  ```jinja2
  class {{ exercise | camel_case }}Test(unittest.TestCase):
  {{ macros.test_cases(cases, test_case, additional_cases) }}
  ```
  For a custom `test_case`, follow `simple_path` in `generator_macros.j2` for
  method indentation and whitespace control.
  Omit the third argument for canonical cases only. The additional-tests heading
  is emitted only when additional cases are supplied and nonempty.
  The helper recursively walks nested `cases` groups in their original order, including grouped additional cases.
  Group descriptions are omitted by default.
  Pass `group_comments=true` to emit group descriptions as comments, including nested and additional groups.
  This does not add group prefixes to test method names; keep custom loops when rendering needs the group context or different logic.
- For a single function call followed by `assertEqual`, use `simple_path`:
  ```jinja2
  {% macro test_case(case) -%}
      {{ macros.simple_path(case, ["basket"]) }}
  {%- endmacro %}
  ```
  The assertion defaults to `assertEqual`.
  Pass `assert_is=true` to preserve an identity assertion, for example `{{ macros.simple_path(case, ["year"], assert_is=true) }}`.
  For Boolean results, `assertIs` distinguishes `True` and `False` from equal values such as `1` and `0`.
  List input field names in positional argument order (for example,
  `["digits", "span"]`). The macro reads those fields from `case.input`, uses
  `python_literal` for arguments and the expected value, and converts the
  property name to snake_case. Bracket access inside the macro is intentional:
  the input field name is dynamic. Keep a custom `test_case` macro for setup,
  input transformations, methods, error cases, or other assertions.
- For error cases, use `assert_error` inside the test method:
  ```jinja2
  {% macro test_call(case) -%}
  {{ case.property | to_snake }}({{ case.input.phrase | python_literal }})
  {%- endmacro %}

  {% macro test_case(case) -%}
      def test_{{ case.description | to_snake }}(self):
          {{ macros.assert_error(case, test_call(case)) | indent(8) }}
  {%- endmacro %}
  ```
  Pass the Python call emitted by the exercise's `test_call` macro.
  The helper checks the exception's exact type and its first argument against `case.expected.error`, serialized with `python_literal`.
  The exception defaults to `ValueError`; pass a Python exception name as the third argument, such as `"MeetupDayException"`, for a custom exception.
  The exception name is a Python identifier from the template, not data from a test case.
  The message defaults to `case.expected.error`.
  To preserve a track-specific message, supply `message="Strands must be of equal length."` as a keyword argument.
  The override is still checked with `assertEqual`; it does not change the exception-type check.
  Keep any per-case setup before the helper and use the same `test_call` macro for successful assertions.
  `exercises/practice/affine-cipher/.meta/template.j2` shows both branches and nested case groups.
  Bowling and two-bucket retain local `assertRaisesRegex` checks for compatibility with existing solutions; their templates document these exceptions.
- All test templates should begin with
  ```jinja2
    {%- import "generator_macros.j2" as macros with context -%}
    {{ macros.canonical_ref() }}

    {{ macros.header()}}
  ```
- All Python class names should be in CamelCase (ex: `TwoFer`).
  - Convert using `{{ "two-fer" | camel_case }}`
- All Python module and function names should be in snake_case
(ex: `high_scores`, `personal_best`).
  - Convert using `{{ "personalBest" | to_snake }}`
- Track-specific tests are defined in the optional file `.meta/additional-test-cases.json`.
- The JSON object defined in `.meta/additional-test-cases.json` should have a single key, `cases`, which has the same structure as the `cases` key in `canonical-data.json`.
- Track-specific tests should be placed after canonical tests in test
files.
- Track-specific tests should be marked in the test file with the following comment:
```
# Additional tests for this track
```


### Layout

Most templates will look something like this:

```Jinja2
{%- import "generator_macros.j2" as macros with context -%}
{{ macros.canonical_ref() }}

{{ macros.header()}}


class {{ exercise | camel_case }}Test(unittest.TestCase):
    {% for case in cases -%}
    def test_{{ case["description"] | to_snake }}(self):
        value = {{ case["input"]["value"] }}
        expected = {{ case["expected"] }}
        self.assertEqual({{ case["property"] }}(value), expected)

    {% endfor %}
    
```


### Overriding Imports

The names imported in `macros.header()` may be overridden by adding
a list of alternate names to import (for example: `clock`):

```Jinja2
{{ macros.header(["Clock"]) }}
```


### Ignoring Properties

On rare occasion, it may be necessary to filter out properties that
are not tested in this track. The `header` macro also accepts an
`ignore` argument (for example: `high-scores`):

```Jinja2
{{ macros.header(ignore=["scores"]) }}
```


## Learning Jinja

Starting with the [Jinja Documentation] is highly recommended, but a complete reading is not strictly necessary.

Additional Resources:
- [Primer on Jinja Templating]
- [Python Jinja tutorial]


## Creating a template

1. Create `.meta/template.j2` for the exercise you are implementing,
  and open it in your editor.
2. Copy and paste the [example layout](#layout) in the template file
  and save.
3. Make the appropriate changes to the template file until it produces
  valid test code, referencing the exercise's `canonical-data.json` for
  input names and case structure.
    - Use the [available macros][macros] to avoid re-writing standardized sections.
    - If you are implementing a template for an existing exercise,
    matching the exact structure of the existing test file is not a
    requirement, but minimizing differences will make PR review a much smoother process for everyone involved.



[Jinja Documentation]: https://jinja.palletsprojects.com/en/3.1.x/
[Jinja2]: https://palletsprojects.com/p/jinja/
[Primer on Jinja Templating]: https://realpython.com/primer-on-jinja-templating/
[Python Jinja tutorial]: http://zetcode.com/python/jinja/
[canonical data]: https://github.com/exercism/problem-specifications/tree/main/exercises
[macros]: ../config/generator_macros.j2
[problem-specifications]: https://github.com/exercism/problem-specifications
