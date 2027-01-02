# Markdown Checks

We use [`markdownlint-cli2`][markdownlint-cli2] to check documentation against the [Exercism Markdown specification][markdown-specification].
The same pinned [`pre-commit hook`][hook-config] runs locally and in CI, using [one shared configuration][lint-config].
A second hook checks Python examples in the separately reviewed [code-example scope][code-scope].
Link checking is separate from these formatting checks.

## Current Scope

The reviewed batch covers these files:

- [Repository guidance for coding agents][agent-guidance]
- [Test generator guide][generator-guide]
- This Markdown tooling guide
- [Python track compatibility notes][track-deviations]
- [Generator diagnostics test guide][generator-test-guide]
- Lists [concept introduction][lists-introduction] and [full concept document][lists-about]
- List Methods [concept introduction][list-methods-introduction] and [full concept document][list-methods-about]
- [Card Games exercise introduction][card-games-introduction]
- [Chaitana's Colossal Coaster exercise introduction][coaster-introduction]
- Strings [concept introduction][strings-introduction] and [full concept document][strings-about]
- String Methods [concept introduction][string-methods-introduction] and [full concept document][string-methods-about]
- [Little Sister's Vocab exercise introduction][vocab-introduction]
- [Little Sister's Essay exercise introduction][essay-introduction]
- Tuples [concept introduction][tuples-introduction] and [full concept document][tuples-about]
- [Tisbury Treasure Hunt exercise introduction][tisbury-introduction]

`CONTRIBUTING.md` has special formatting and needs a separate review before it is added.
Other student-facing documentation, exercise documents, and generated content remain outside this reviewed batch.
Add more files to the `globs` list in `.markdownlint-cli2.yaml` as they are reviewed.
The hook runs the entire small batch whenever Markdown files are committed.
CI checks the batch when a pull request or push to `main` changes Markdown files or the Markdown tooling configuration.
The checks report problems without rewriting files.

### Documentation-Only Changes

The Exercises check workflow first detects which checks a change needs.
Markdown and exercise checks can then run independently.
When every changed file ends in `.md`, the housekeeping and Python-version jobs report that exercise checks were skipped.
This applies to both pull requests and the push to `main` after merging.
This avoids blocking documentation-only PRs on unrelated generated-test drift.
The existing job names are preserved, so branch-protection checks can still complete.

Changes to exercise code, `Jinja` templates, exercise data, shared dependencies, or workflow files trigger the full exercise checks, even when the change also contains Markdown edits.
The explicitly identified documentation-tooling files use documentation checks instead, as described under Python Examples below.
Renames consider both the old and new paths, so renaming a code file to a Markdown filename cannot bypass the exercise checks.
Pushes are compared with their previous branch tip, covering the entire push rather than just its last commit.
Missing event data defaults to full checks so that comparison errors fail the check instead of silently skipping it.
Other workflows, including `Configlet` and translation checks, keep their existing behavior.

Markdown checks are skipped for code-only changes.
They still run when `.markdownlint-cli2.yaml`, `.pre-commit-config.yaml`, `requirements-markdown.txt`, or the Exercises check workflow changes, even if no Markdown text changed.
This verifies changes to the lint rules, dependencies, and CI setup themselves.
CI caches the hook environment by runner operating system, architecture, and pinned tooling files, so unchanged hook dependencies can be reused.

### Explicit Exclusions

The root `README.md` is excluded because it is a GitHub landing page with intentional custom HTML formatting, not a document rendered on the Exercism website.
Practice-exercise `.docs/instructions.md` and `.docs/introduction.md` files are also excluded so the check does not report formatting problems in generated copies of canonical prose.
For canonical content, make corrections in [`problem-specifications`][problem-specifications] and regenerate the local documents with `Configlet`.
The exclusions live in the `ignores` list and continue to apply when the reviewed batch expands.

Python-specific `.docs/instructions.append.md` and `.docs/introduction.append.md` files are locally maintained sources, so these exclusions do not cover them.
They can be added in a future exercise-documentation batch after review.
Track-only exercises may also have locally authored instructions; review their source and generation process separately before deciding how to check them.

## Local Setup

From the repository root, install the pinned tooling in your Python environment:

```sh
python -m pip install -r requirements-markdown.txt
```

To enable automatic checks before commits:

```sh
pre-commit install
```

`Pre-commit` creates an isolated environment for the hook and downloads the pinned `Node.js` runtime and npm packages on its first run.
You do not need a separate global installation of `markdownlint` or `Node.js`.
The first run needs network access; later runs reuse the installed environment.
These dependencies are for documentation checks and are not part of the exercise test runner.

## Running Checks

Run the same command used in CI:

```sh
pre-commit run --all-files
```

Although the command says `--all-files`, the formatting hook only checks the files listed in `.markdownlint-cli2.yaml`, and the Python-example hook only checks `config/markdown-code.json`.
Other Markdown files are not added to either scope by this command.
If a check fails, use the reported file, line number, and rule name to make the correction, then rerun the command.
For a commit, stage the corrected files and commit again.
Rule explanations are in the [markdownlint rule reference][rule-reference].

If pre-commit reports "Your pre-commit configuration is unstaged", make sure `.pre-commit-config.yaml` is included in the files selected for the commit.
Some editors create partial commits from a selection, temporarily leaving other files outside the commit even when Git previously showed them as staged.
When splitting tooling changes into several commits, include the changed hook configuration with its supporting tooling first, then commit the remaining groups.
Reinstalling the hook is unnecessary because the installed hook reads the repository configuration each time it runs.

### Reading a Failure

Look for lines containing `error`, such as:

```text
docs/GENERATOR.md:133:21 error max-one-sentence-per-line Max 1 sentence should be on a line
```

Here, `docs/GENERATOR.md` is the file, `133` is the line number, and `21` is the column.
The rule name is `max-one-sentence-per-line`, followed by an explanation of the problem.
Some rules report only a line number, without a column.
For example, `MD053` with a duplicate-reference message means a reference label is defined twice; an anchor destination such as `#learning-jinja` is valid.

The standard command omits `--show-diff-on-failure` to keep this output focused on diagnostics.
That optional flag prints the current `Git` diff, including pre-existing edits unrelated to the reported errors.
Lines beginning with `+` or `-` in that diff are changes, not additional lint findings.
**The Markdown hook does not rewrite files.**

## Python Examples

The [Python-example checker][code-checker] handles both REPL transcripts and plain Python fences using Python 3.15, matching CI.
It uses the standard library and the Python environment you already selected, including a Conda environment, without installing another package or creating another hook environment.
The `pre-commit run --all-files` command runs both formatting and Python-example checks.
You can also run the example checker directly:

```sh
python3 bin/check_markdown_code.py
python3 bin/check_markdown_code.py concepts/lists/about.md
```

The explicit [file list][code-scope] starts with the reviewed Lists, List Methods, Strings, String Methods, Tuples, Sequences, and Walrus documents and their exercise introductions.
It is separate from the formatting `allowlist` because the two checks have different review scopes.
The wider concept-document inventory is a review backlog, not permission to execute all examples immediately.
Code-checker source, configuration, and fixture changes select documentation CI checks without triggering the exercise suite.

### REPL Transcripts

Use a `python` or `pycon` fence with normal `>>>` and `...` prompts and the expected output.
The checker executes the examples with `doctest` and verifies their results, including displayed tracebacks for intentional exceptions.
Examples in the same document share variables and definitions across blocks.
Different documents run in separate processes, with a time limit to catch non-terminating examples.
`Doctest` options such as `+ELLIPSIS` and `+SKIP` remain available, and skipped examples are counted in the summary.
Keep transcript formatting exact so changed output is meaningful feedback.

### Plain Python

Ordinary `python`, `python3`, or `py` fences are compiled to check syntax without running their code.
This accepts illustrative calls to functions supplied by surrounding prose, such as the Walrus sensor example, while still catching malformed Python.
Syntax checking alone does not verify returned values or comments describing expected results.
Prefer a `REPL` transcript when the displayed result is part of what students should learn.

A plain setup block used by later REPL examples must be marked for execution.
Place this hidden Markdown comment immediately before the fence, with an optional blank line:

````markdown
[comment]: # (python-check: run)

```python
def double(number):
    return number * 2
```

```python
>>> double(3)
6
```
````

Only mark reviewed code that can run with the documented local context.
**Setup blocks share the document's namespace with REPL examples.**
The three Sequences helper definitions use this marker because later REPL examples call them.
Use `[comment]: # (python-check: syntax)` immediately before the fence to force syntax-only checking when a Python string contains literal REPL prompts.

### Intentional Fragments

An incomplete class skeleton or deliberately invalid syntax can be useful teaching material.
Mark that block explicitly with a reason instead of weakening checks for the whole document:

````markdown
[comment]: # (python-check: skip: incomplete class skeleton used to explain structure)

```python
class Example:
    # The body will be added in the next section.
```
````

The checker will report the skipped block and its reason.
Missing reasons, unknown markers, detached markers, malformed prompts, and unclosed fences will all fail the check.
Keep plain source and `REPL` transcripts in separate fences so source code before a REPL prompt is not silently ignored by `doctest`.
Python examples inside Exercism admonitions are also checked.
Exercism admonitions must use tilde fences, such as `~~~~exercism/note`, even if a formatter prefers backticks.
Ordinary Python fences can use either tildes or backticks, and closing fences must match the opening character and be at least as long.

### Adding or Editing an Exercise

1. Make sure to label all Python fences and choose whether to show a `REPL` result or a plain Python illustration.
2. Use `python-check: run` for plain setup that later examples need, and `python-check: skip: <reason>` for intentional incomplete or invalid fragments.
3. Add reviewed document paths to `config/markdown-code.json`, keeping the file list alphabetized.
4. Run the example checker and `pre-commit run --all-files` using Python 3.15 before submitting the change.

Most examples need no annotations beyond their fence language and normal `REPL` prompts.
The checker validates existing documents without rewriting them or inserting annotations automatically.
Future concept-exercise templates can emit known setup annotations alongside generated examples, with the same checks validating their output.

A failure reports the Markdown filename and line, with expected and actual output for a result mismatch.
The summary distinguishes REPL examples, syntax-checked Python blocks, executed setup blocks, and skips so syntax-only checks cannot be mistaken for execution.
When changing the checker or its fixtures, run the focused regressions described in the [tooling test guide][generator-test-guide].

## Formatting Conventions

- Start each document with one level-one heading and use `#` headings throughout.
- Follow heading levels in order without skipping levels, and use at most four heading levels.
- Use `-` for unordered lists.
- Write one complete sentence per source line, without wrapping prose to a fixed character width.
- Use reference links with descriptive text and keep their definitions at the bottom of the document, except when using them inside Exercism admonitions.
- Label fenced code blocks with the language they contain.
- Prefer Markdown syntax when it can replace HTML; Exercism still permits inline HTML where needed.
- Use Markdown comments such as `[comment]: # (A maintainer note.)` instead of HTML comments.

The lint configuration disables the fixed line-length rule (`MD013`) and the HTML prohibition (`MD033`), as recommended by the Exercism specification.
The configuration also allows mixed tilde/backtick fences (`MD048`) for Exercism admonitions and exempts Markdown comment labels from unused-reference checks (`MD053`).
The emphasis-style rule (`MD049`) is disabled so both `_italics_` and `*italics*` are accepted, including within the same document.
The link-style rule (`MD054`) requires reference links instead of inline links and bare autolinks.
An additional [sentence rule][sentence-rule] detects multiple sentences on the same prose line.
It ignores code and tables and supports exceptions for abbreviations.

Some conventions still need review: the sentence rule permits a sentence split across lines, and the current rules do not enforce the four-level heading limit or the location of reference definitions.
These are not automatically corrected by this setup.
Wording and other editorial guidance remain part of human review, following [Exercism's style guide][style-guide].

### Exercism Admonitions

Exercism renders fenced `exercism/note`, `exercism/caution`, and `exercism/advanced` blocks separately.
A link used inside one of these blocks needs its definition inside the same block:

```markdown
~~~~exercism/note
Read the [Markdown specification][markdown-specification] for details.

[markdown-specification]: https://exercism.org/docs/building/markdown/markdown
~~~~
```

Keep that definition inside the block even when the surrounding document has references at the bottom.
`Markdownlint` treats these blocks as fenced code rather than checking their contents as Markdown prose.
Review their internal formatting and reference scope manually, including the rendered result when changing them.

## Adding Another Batch

Clean up and review a small set of documents, then add their paths to `.markdownlint-cli2.yaml`.
Run the local check before opening the PR and review the rendered Markdown as well as the source diff.
For exercise documents, identify which files are generated and change the source rather than editing generated output directly.
Keep any new rule exceptions narrow and explain their purpose in the configuration.

[agent-guidance]: ../AGENTS.md
[card-games-introduction]: ../exercises/concept/card-games/.docs/introduction.md
[code-checker]: ../bin/check_markdown_code.py
[code-scope]: ../config/markdown-code.json
[coaster-introduction]: ../exercises/concept/chaitanas-colossal-coaster/.docs/introduction.md
[essay-introduction]: ../exercises/concept/little-sisters-essay/.docs/introduction.md
[generator-guide]: GENERATOR.md
[generator-test-guide]: ../tests/README.md
[hook-config]: ../.pre-commit-config.yaml
[lint-config]: ../.markdownlint-cli2.yaml
[list-methods-about]: ../concepts/list-methods/about.md
[list-methods-introduction]: ../concepts/list-methods/introduction.md
[lists-about]: ../concepts/lists/about.md
[lists-introduction]: ../concepts/lists/introduction.md
[markdown-specification]: https://exercism.org/docs/building/markdown/markdown
[markdownlint-cli2]: https://github.com/DavidAnson/markdownlint-cli2
[problem-specifications]: https://github.com/exercism/problem-specifications
[rule-reference]: https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md
[sentence-rule]: https://github.com/aepfli/markdownlint-rule-max-one-sentence-per-line
[string-methods-about]: ../concepts/string-methods/about.md
[string-methods-introduction]: ../concepts/string-methods/introduction.md
[strings-about]: ../concepts/strings/about.md
[strings-introduction]: ../concepts/strings/introduction.md
[style-guide]: https://exercism.org/docs/building/markdown/style-guide
[tisbury-introduction]: ../exercises/concept/tisbury-treasure-hunt/.docs/introduction.md
[track-deviations]: TRACK-DEVIATIONS.md
[tuples-about]: ../concepts/tuples/about.md
[tuples-introduction]: ../concepts/tuples/introduction.md
[vocab-introduction]: ../exercises/concept/little-sisters-vocab/.docs/introduction.md
