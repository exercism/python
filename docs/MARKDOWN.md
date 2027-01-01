# Markdown Checks

We use [`markdownlint-cli2`][markdownlint-cli2] to check documentation against the [Exercism Markdown specification][markdown-specification].
The same pinned [`pre-commit hook`][hook-config] runs locally and in CI, using [one shared configuration][lint-config].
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

Any changed Python code, `Jinja` template, `JSON` data, dependency file, or workflow file triggers the full exercise checks, even when the change also contains Markdown edits.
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

Although the command says `--all-files`, the Markdown hook only checks the files listed in `.markdownlint-cli2.yaml`.
Other Markdown files are not added to the lint scope by this command.
If a check fails, use the reported file, line number, and rule name to make the correction, then rerun the command.
For a commit, stage the corrected files and commit again.
Rule explanations are in the [markdownlint rule reference][rule-reference].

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
