<br>

<img align="left" width="90" height="90" src="https://github.com/exercism/website-icons/blob/main/tracks/python.svg">
<p vertical-align="middle"><h1>Contributing</h1></p>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[![Exercism_II](https://img.shields.io/badge/Exercism--Built-9101FF?logo=python&logoColor=FFDF58&labelColor=3D7AAB&label=Python%203.15%20Powered)](https://exercism.org)
&nbsp;&nbsp;[![Discourse topics](https://img.shields.io/discourse/topics?color=8A08E6&label=Connect%20&labelColor=FFDF58&logo=Discourse&logoColor=8A08E6&server=https%3A%2F%2Fforum.exercism.org&style=social)](https://forum.exercism.org)
&nbsp; [![Build Status](https://github.com/exercism/python/workflows/Exercises%20check/badge.svg)](https://github.com/exercism/python/actions?query=workflow%3A%22Exercises+check%22)
&nbsp;&nbsp;[![Exercism_III](https://img.shields.io/badge/PAUSED-ffd141?labelColor=3D454D&label=Contributions)](https://exercism.org/blog/freeing-our-maintainers)


<br>

> [!IMPORTANT]
> <h3><mark><b>We are not accepting community contributions at this time.</b></mark></h3>
>  <table>
>     <tr>
>    <img align="left" width="95" height="95" src="https://github.com/exercism/website-icons/blob/main/exercises/health-statistics.svg">
>
>    We love our community. 
 We're grateful you are interested in improving the Python track. 
 But our maintainers are **not accepting community contributions at this time.**  
>    If you would like to suggest a change / discuss an issue, <mark><b>please open a [thread on the forum](https://forum.exercsim.org).</b></mark>
>
>    _We're going to change this policy in the New Year - so make sure to check back!_
>    </tr>
>   </table>

<br>

## Did you find a bug?

_Our track is always a work in progress!_

While contributions are paused, we ask that you <mark>[**open a thread in our community forum**](https://forum.exercsim.org)</mark> to let us know what you have found/suggest.

- Try to ensure the bug was not already reported by searching for it first.
- Be sure to include <mark> a **title** and a **clear description**</mark>, as much additional information as possible, and **code samples** (where relevant).

<br>

## Do you want to write a patch that fixes a bug?

<mark><b>Our maintainers are not accepting community contributions at this time.</b></mark>  
<br>
Until the pause on contributions ends, all PRs from the larger community will be **automatically closed** with a note.  
We ask that you <mark>[**open a thread in our community forum**](https://forum.exercsim.org)</mark> to discuss any potential changes. Changes may or may not be approved, depending on the forum discussion.

Please read this [community blog post][freeing-maintainers] for additional details.
<br>

We're leaving the track contributing docs below for our long-term collaborators and maintainers.

<br>
<details>
 <summary><b>Python Track Contributing Docs</b></summary>
<br>
<img align="left" width="80" height="75" src="https://github.com/exercism/website-icons/blob/main/exercises/hello-world.svg">
<p vertical-align="middle"><h2 id="in-general">In General</h2></p>
<br>

- Maintainers are happy to review and help troubleshoot. If you need help, please comment in the PR/issue.
  - Helpers may be in a different timezone from you, or busy with other tasks. Please keep that in mind.
  - Please mark your PR as a **`[draft]`**, if you would like in-progress feedback/discussion.
  - PR titles & descriptions should make clear **_what_** has changed and **_why_**.
  - Center your PR on a single exercise, issue, or change. Link to related forum discussions or issues.
  - Requests are reviewed as soon as is practical/possible.
  - <mark>**Please wait at least 72 hours before pinging or `@`ing maintainers directly.**</mark>
  
<br>
    
- [ Open an issue ][open-an-issue] and discuss your idea with maintainers _**before**_:
  - creating a PR making significant or breaking changes,
  - changing multiple exercises, even if it corrects typos or other "small" errors,
  - any change that is going to require doing a lot of verification work (_on your part or the maintainer's part_).

 <br>

- We (mostly) follow [PEP8][pep8] (["For Humans" version here][pep8-for-humans]).
    In particular, we (mostly) follow the [Google flavor][google-coding-style] of PEP8, with a loosened 120 characters per line.
- All files should have a proper [EOF][eol]. This means one newline (`\n`) at the end of the final line in text files.
- &nbsp;⚠️&nbsp; watch out for trailing spaces, extra blank lines, extra spaces, and spaces _in_ blank lines.
- CI is going to run **a lot** of checks. Pay attention to failures & try to understand and fix them.

<br>

  <details>
    <summary><b><em>Pre-PR Checklist</em></b></summary>
    <br>

1.  &nbsp;Run [`configlet-lint`][configlet-lint] if the track [config.json][config-json] has been modified.
2.  &nbsp;Run the [Markdown checks][markdown-checks] for the documentation currently covered by linting.
4.  &nbsp;Run [flake8][flake8] ([_config file_][.flake8]) & [pylint][pylint] ([_config file_][pylintrc]) to ensure all Python code files conform to general code style standards.
5.  &nbsp;Run `test/check-exercises.py [EXERCISE]` to check if your test changes function correctly.
6.  &nbsp;Use PyTest to run the `example.py` or `exemplar.py` file against the exercise test file to ensure that it passes without error.
7.  &nbsp;If you modified or created a `hints.md` file for a practice exercise, [regenerate][regenerate] it.

  </details>
<br>

<br>
<img align="left" width="60" height="50" src="https://user-images.githubusercontent.com/5923094/204436863-2ebf34d1-4b16-486b-9e0a-add36f4c09c1.svg">
<p vertical-align="middle"><h2 id="prose-writing-style-and-standards">Prose Writing Style & Standards</h2></p>

<br>

Non-code content (_exercise introductions & instructions, hints, concept write-ups, documentation etc._) should be written in [American English][american-english]. 
We strive to watch [the words we use][the-words-that-we-use].

When a word or phrase usage is contested/ambiguous, we default to what is best understood by our international community of learners, even if it "sounds a little weird" to a "native" American English speaker.

Our documents use [Markdown][markdown-language], with certain [alterations][exercism-markdown-widgets] & [additions][exercism-internal-linking]. 
Here is our full [Markdown Specification][exercism-markdown-specification].
We are introducing [Markdown checks][markdown-checks] in small batches; that guide explains the current scope and local setup.

<br>
<img align="left" width="70" height="65" src="https://github.com/exercism/website-icons/blob/main/tracks/python.svg">
<p vertical-align="middle"><h2 id="coding-standars">Coding Standards</h2></p>

<br>

1.  We (mostly) follow [PEP8][pep8] (["For Humans" version here][pep8-for-humans]).
    In particular, we (mostly) follow the [Google flavor][google-coding-style] of PEP8, with a loosened 120 characters per line.
3.  We use [flake8][flake8] to help us format Python code nicely.
    Our `flake8` config file is [.flake8][.flake8] in the top level of this repo.
4.  We use [pylint][pylint] to catch what `flake8` doesn't.
    Our `pylint` config file is [pylintrc][pylintrc] in the top level of this repo.
5.  We use [yapf][yapf] to auto-format our python files.
    Our `.style.yapf` config file is [.style.yapf][.style.yapf] in the top level of this repo.

<br>

<details>
    <summary>General Code Style Summary</summary>
<br>

- _**Spaces**_, never `tabs`
- **4 space** indentation
- **120 character per line limit**
- Variable, function, and method names should be `lower_case_with_underscores` (_aka "snake case"_)
- Classes should be named in `TitleCase` (_aka "Pascal case"_)
- **No single letter variable names** outside of a `lambda`. This includes loop variables and comprehensions.
- Refrain from putting `list`, `tuple`, `set`, or `dict` members on their own lines.
  Fit as many data members as can be easily read on one line, before wrapping to a second.
- If a data structure spreads to more than one line and a break (_for clarity_) is needed, prefer breaking after the opening bracket.
- Avoid putting closing brackets on their own lines. Prefer closing a bracket right after the last element.
- Use **`'`** and not **`"`** as the quote character by default.
- Use **`"""`** for docstrings.
- Prefer [implicit line joining][implicit-line-joining] for long strings.
- Prefer enclosing imports in **`()`**, and putting each on their own line when importing multiple methods.
- Two lines between `Classes`, one line between `functions`. Other vertical whitespace as needed to help readability.
- Always use an **`EOL`** (`\n`) to end a file.

 </details>

<details>
    <summary>Test File Style (<em>concept exercises</em>)</summary>
<br>

- [Unittest.TestCase][unittest] syntax, with [PyTest][pytest] as a test runner.
  - We are transitioning to using more PyTest features/syntax, but are leaving `Unittest` syntax in place where possible.
  - Always check with a maintainer before introducing a PyTest feature into your tests.
- Test **Classes** should be titled `<ExerciseSlug>Test`. **e.g.** `class CardGamesTest(unittest.TestCase):`
- Test method names should begin with `test_`. Try to make test case names descriptive but not too long.
- Favor [_parameterizing_][distinguishing-test-iterations] tests that only vary input data. Use [unittest.TestCase.subTest][subtest] for parameterization.
  - An [example from Guido's Gorgeous Lasagna][guidos-gorgeous-lasagna-testfile].
  - A second [example from Card Games][card-games-testfile].
- Avoid excessive line breaks or indentation - particularly in parameterized tests.
  - Excessive breaks & indentation within the `for` loops cause issues when formatting the test code for display on the website.
- Use [`enumerate()`][enumerate] where possible when indexes are needed. See [Card Games][card-games-testfile] for example usage.
- Favor using names like `inputs`, `data`, `input_data`, `test_data`, or `test_case_data` for test inputs.
- Favor using names like `results`, `expected`, `result_data`, `expected_data`, or `expected_results` for test outcomes.
- Favor putting the assert failure message outside of `self.assert()`. Name it `failure_msg`. See [Card Games][card-games-testfile] for example usage.
- Favor `f-strings` for dynamic failure messages. Please make your error messages as relevant and human-readable as possible.
- We relate test cases to **task number** via a custom [PyTest Marker][pytestmark].
  - These take the form of `@pytest.mark.task(taskno=<task-number-here>)`. See [Guido's Gorgeous Lasagna][guidos-gorgeous-lasagna-testfile] for an example.
- We prefer **test data files** when test inputs/outputs are verbose.
  - These should be named with `_data` or `_test_data` at the end of the filename, and saved alongside the test case file.
  - See the [Cater-Waiter][cater-waiter] exercise directory for an example of this setup.
  - **Test data files** need to be added under an `editor` key within [`config.json "files"`][exercise-config-json].
  - Check with a maintainer if you have questions or issues, or need help with an exercise `config.json`.
- For new test files going forward, omit `if __name__ == "__main__": unittest.main()`.
- Lint with both `flake8` and `pylint`.
  - Both linters are known to toss false-positives for some testing patterns.
  - Where necessary, deploy the [`#noqa`][flake8-noqa] or [`#pylint disable=<check-name>`][pylint-disable-check] comments to suppress false-positive warnings. - See **line 16** of [Guido's Gorgeous Lasagna][guidos-gorgeous-lasagna-testfile] test file for an example of an override.

 </details>
 <br>

If you have any questions or issues, don't hesitate to ask the maintainers -- they're always happy to help.

Some of our code is old and does not (yet) conform to all these standards.  
_We know it, and trust us, we are working on fixing it._ 
If you see something, say something - it'll motivate us to fix it - but please refrain from running spell checkers, linters, grammar checkers or other automated tools on the entire content of the repo.

 <br>

<img align="left" width="70" height="65" src="https://github.com/exercism/website-icons/blob/main/tracks/python.svg">
<p vertical-align="middle"><h2>Language Versions</h2></p>

<br>

This track officially supports Python `3.11 - 3.15.2` for students completing exercises.  
The track `test runner`, `analyzer`, and `representer` run in docker on `python:3.15.2-alpine3.24`.

Although the majority of test cases are written using `unittest.TestCase`,

- All exercises should be written for compatibility with Python `3.11` - `3.15.2`.
- Version backward _incompatibility_ (_e.g_ an exercise using features introduced in Python `3.15+` that would not work in Python `3.11`-`3.14`) should be clearly noted in any exercise hints, links, introductions or other notes.

- Here is an example of how the Python documentation handles [version-tagged &nbsp;🏷&nbsp;][version-tagged-language-features] feature introduction.

- _Most_ exercises will work with Python `3.6+`, and _many_ are compatible with Python `2.7+`. Please do not change existing exercises to add new language features without consulting with a maintainer first. We &nbsp;💙&nbsp; modern Python, but we _also_ want to avoid student confusion when it comes to which Python versions support brand-new features.

* All test suites and example solutions must work in all Python versions that we currently support, or be clearly annotated where there are exceptions.
* When in doubt about a feature, please check with maintainers.

<br>

<img align="left" width="80" height="80" src="https://github.com/exercism/website-icons/blob/main/exercises/developer-privileges.svg">
<p vertical-align="middle"><h2>A Little More on Exercises</h2></p>

<br>

- Each exercise must be self-contained. Please do not use or reference files that reside outside the given exercise directory. "Outside" files will not be included if a student fetches the exercise via the CLI.

- Each exercise/problem should include a complete test suite, an example/exemplar solution, and a stub file ready for student implementation.

- For specifications, refer to [Concept Exercises][concept-exercises], or [Practice Exercises][practice-exercises] depending on which type of exercise you are contributing to.

- **Practice exercise** descriptions and instructions come from a centralized, cross-track [problem specifications][problem-specifications] repository.

  - <mark>Any updates or changes need to be proposed/approved in `problem-specifications` first.</mark>
  - If Python-specific changes become necessary, they need to be appended to the canonical instructions by creating a `instructions.append.md` file in this (`exercism/python`) repository.

- Practice Exercise **test S\suits** for most practice exercises are similarly [auto-generated][auto-generated-files] from data in [problem specifications][problem-specifications].

  - Any changes to them need to be proposed/discussed in the `problem-specifications` repository and approved by **3 track maintainers**, since changes could potentially affect many (_or all_) exercism language tracks.
  - If Python-specific test changes become necessary, they can be appended to the exercise `tests.toml` file.
  - [ **Please file an issue**][open-an-issue] and check with maintainers before adding any Python-specific tests.

  <br>
  <br>
  <details>
    <summary>
     ✅&nbsp;&nbsp;&nbsp;New Concept Exercise Checklist
   </summary>
   <br>

  - [ ] `.docs/hints.md`
  - [ ] `.docs/instructions.md`
  - [ ] `.docs/introduction.md`
  - [ ] `.meta/config.json`
  - [ ] `.meta/design.md`
  - [ ] `.meta/exemplar.py` (_exemplar solution_)
  - [ ] `<exercise-slug>_test.py` (_test file_)
  - [ ] `<exercise-slug>.py` (_stub file_)
  - [ ] `concepts/../introduction.md`
  - [ ] `concepts/../about.md`
  - [ ] `concepts/../links.json`
  - [ ] `concepts/../.meta/config.json`

  </details>

  <details>
   <summary>
    ✅&nbsp;&nbsp;&nbsp;New Practice Exercise Checklist
   </summary>
   <br>

  - [ ] `.docs/instructions.md`(**required**)
  - [ ] `.docs/introduction.md`(_optional_)
  - [ ] `.docs/introduction.append.md`(_optional_)
  - [ ] `.docs/instructions.append.md` (_optional_)
  - [ ] `.docs/hints.md`(_optional_)
  - [ ] `.meta/config.json` (**required**)
  - [ ] `.meta/example.py` (**required**)
  - [ ] `.meta/design.md` (_optional_)
  - [ ] `.meta/template.j2` (_template for generating tests from canonical data_)
  - [ ] `.meta/tests.toml` (_tests configuration from canonical data_)
  - [ ] `<exercise-slug>_test.py` (_**auto-generated from canonical data**_)
  - [ ] `<exericse-slug>.py` (**required**)

  </details>

<br>
<img align="left" width="80" height="80" src="https://github.com/exercism/website-icons/blob/main/exercises/anagrams.svg">
<p vertical-align="middle"><h2>External Libraries and Dependencies</h2></p>

<br>

Our tooling (_runners, analyzers, and representers_) runs in isolated docker containers. 
Because of this, **exercises cannot rely on third-party or external libraries.** 
Any library needed for an exercise or exercise tests must be incorporated as part of the tooling build, and noted for students who are using the CLI to solve problems locally.

If your exercise depends on a third-party library (_i.e. not included in standard CPython_), please consult with maintainers about it. 
We may or may not be able to accommodate the package.

<br>
<img id="auto-generated-files" align="left" width="95" height="90" src="https://github.com/exercism/website-icons/blob/main/exercises/forth.svg">
<p vertical-align="middle"><h2>Auto-Generated Test Files and Test Templates</h2></p>

<br>

[**Practice exercises**][practice-exercise-files] inherit their definitions from the [problem-specifications][problem-specifications] repository in the form of _description files_. 
Exercise introductions, instructions and (_in the case of **many**, but not **all**_) test files are then machine-generated for each language track.

Changes to practice exercise _specifications_ should be raised/PR'd in [problem-specifications][problem-specifications] and approved by **3 track maintainers**.
After an exercise change has gone through that process, related documents and tests for the Python track will need to be [re-generated](#generating-practice-exercise-documents) via [configlet][configlet]. 
Configlet is also used as part of the track CI, essential track and exercise linting, and other verification tasks.

If a practice exercise has an auto-generated `<exercise_slug>_test.py` file, there will be a `.meta/template.j2` and a `.meta/tests.toml` file in the exercise directory. 
If an exercise implements Python track-specific tests, there may be a `.meta/additional_tests.json` to define them. 
These `additional_tests.json` files will automatically be included in test generation.

_Exercise Structure with Auto-Generated Test Files_

```Bash
[<exercise-slug>/
├── .docs
│   └── instructions.md
├── .meta
│   ├── config.json
│   ├── example.py
│   ├── template.j2
│   └── tests.toml
├── <exercise_slug>.py #stub file
└── <exercise_slug_test.py #test file
```

<br>

Practice exercise `<exercise_slug>_test.py` files are generated/regenerated via the [Python Track Test Generator][python-track-test-generator].  
Please reach out to a maintainer if you need any help with the process.

<br>
<img id="implementing-practice-exercise-tests" align="left" width="75" height="75" src="https://github.com/exercism/website-icons/blob/main/exercises/equilateral-triangle.svg">
<p vertical-align="middle"><h2>Implementing Practice Exercise Tests</h2></p>
<br>

If an unimplemented exercise has a `canonical-data.json` file in the [problem-specifications] repository, a generation template must be created. See the Python track [test generator documentation][python-track-test-generator] for more information.

If an unimplemented exercise does not have a `canonical-data.json` file, the test file must be written manually.

<br>
<img id="practice-exercise-example-solutions" align="left" width="75" height="75" src="https://github.com/exercism/website-icons/blob/main/exercises/character-study.svg">
<p vertical-align="middle"><h2>Implementing Practice Exercise Example Solutions</h2></p>
<br>

**Example solution files serve two purposes only:**

1. Verification of the tests
2. Example implementation for mentor/student reference

Practice exercise `example.py` files (_unlike concept exercise `exemplar.py` files_) are **NOT** intended as as a "best practice" or "standard".  
They are provided as proof that there is an acceptable and testable answer to the practice exercise.
Please resist the urge to "optimize" or "update" them unless they are egregiously out-of-date or misleading.

<br>
<img id="implementing-track-specific-practice-exercises" align="left" width="75" height="75" src="https://github.com/exercism/website-icons/blob/main/exercises/darts.svg">
<p vertical-align="middle"><h2>Implementing Track-specific Practice Exercises</h2></p>
<br>

Implementing Track-specific Practice Exercises is similar to implementing a `canonical` exercise that has no `canonical-data.json`. 
But in addition to the tests, the exercise documents (_instructions, etc._) will also need to be written manually. 
Carefully follow the structure of generated exercise documents and the [exercism practice exercise specification][practice-exercises].

<br>

<p verticle-align="middle"><img id="generating-practice-exercise-documents" align="left" width="75" height="75" src="https://github.com/exercism/website-icons/blob/main/exercises/rest-api.svg"><h2>Generating Practice Exercise Documents</h2></p>
<br>
<b>You will need</b>

1. A local clone of the [problem-specifications] repository.  
2. [configlet]

<p><b>For Individual Exercises</b><p><img id="regenerating-individual-exercise-documents" align="left" width="45" height="45" src="https://github.com/exercism/website-icons/blob/main/exercises/doubly-linked-list.svg"></p>

```bash
configlet generate <path/to/track> --spec-path path/to/problem/specifications --only example-exercise
```

<p><b>For all Practice Exercises</b><p><img id="regenerating-all-practice-exercise-documents" align="left" width="45" height="45" src="https://github.com/exercism/website-icons/blob/main/exercises/doubly-linked-list.svg"></p>

```bash
configlet generate <path/to/track> --spec-path path/to/problem/specifications
```


<br>
</details>


[.flake8]: https://github.com/exercism/python/blob/main/.flake8
[.style.yapf]: https://github.com/exercism/python/blob/main/.style.yapf
[american-english]: https://github.com/exercism/docs/blob/main/building/markdown/style-guide.md
[auto-generated-files]: #auto-generated-files
[card-games-testfile]: https://github.com/exercism/python/blob/main/exercises/concept/card-games/lists_test.py
[cater-waiter]: https://github.com/exercism/python/tree/main/exercises/concept/cater-waiter
[concept-exercises]: https://github.com/exercism/docs/blob/main/building/tracks/concept-exercises.md
[config-json]: https://github.com/exercism/python/blob/main/config.json
[configlet-lint]: https://github.com/exercism/configlet#configlet-lint
[configlet]: https://github.com/exercism/docs/blob/main/building/configlet/generating-documents.md
[distinguishing-test-iterations]: https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[eol]: https://en.wikipedia.org/wiki/Newline
[exercise-config-json]: https://github.com/exercism/docs/blob/main/building/tracks/concept-exercises.md#full-example
[exercism-internal-linking]: https://github.com/exercism/docs/blob/main/building/markdown/internal-linking.md
[exercism-markdown-specification]: https://github.com/exercism/docs/blob/main/building/markdown/markdown.md
[exercism-markdown-widgets]: https://github.com/exercism/docs/blob/main/building/markdown/widgets.md
[exercism-website]: https://exercism.org/
[flake8-noqa]: https://flake8.pycqa.org/en/stable/user/violations.html#ignoring-violations-with-flake8
[flake8]: http://flake8.pycqa.org/
[forum]: https://forum.exercism.org/
[freeing-maintainers]: https://exercism.org/blog/freeing-our-maintainers
[google-coding-style]: https://google.github.io/styleguide/pyguide.html
[guidos-gorgeous-lasagna-testfile]: https://github.com/exercism/python/blob/main/exercises/concept/guidos-gorgeous-lasagna/lasagna_test.py
[implicit-line-joining]: https://google.github.io/styleguide/pyguide.html#32-line-length
[markdown-language]: https://enterprise.github.com/downloads/en/markdown-cheatsheet.pdf
[open-an-issue]: https://github.com/exercism/python/issues/new/choose
[pep8-for-humans]: https://pep8.org/
[pep8]: https://peps.python.org/pep-0008/
[practice-exercises]: https://github.com/exercism/docs/tree/main/building/tracks/practice-exercises#practice-exercises
[practice-exercise-files]: https://github.com/exercism/docs/tree/main/building/tracks/practice-exercises#exercise-files
[markdown-checks]: docs/MARKDOWN.md
[problem-specifications]: https://github.com/exercism/problem-specifications
[pylint-disable-check]: https://pylint.readthedocs.io/en/stable/user_guide/messages/message_control.html#block-disables
[pylint]: https://pylint.readthedocs.io/en/stable/user_guide/installation/index.html
[pylintrc]: https://github.com/exercism/python/blob/main/pylintrc
[pytest]: https://docs.pytest.org/en/stable/contents.html
[pytestmark]: https://docs.pytest.org/en/stable/example/markers.html
[python-syllabus]: https://exercism.org/tracks/python/concepts
[python-track-test-generator]: https://github.com/exercism/python/blob/main/docs/GENERATOR.md
[regenerate]: #generating-practice-exercise-documents
[subtest]: https://docs.python.org/3/library/unittest.html#unittest.TestCase.subTest
[the-words-that-we-use]: https://github.com/exercism/docs/blob/main/community/good-member/words.md
[unittest]: https://docs.python.org/3/library/unittest.html#unittest.TestCase
[version-tagged-language-features]: https://docs.python.org/3/library/stdtypes.html#dict.popitem
[yapf]: https://github.com/google/yapf
