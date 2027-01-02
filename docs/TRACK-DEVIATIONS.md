# Python Track Problem Specifications Compatibility Notes

`Canonical data` describes language-independent exercise behavior, but some Python exercises expose a different API or have other established test requirements.
This document describes track-specific adaptations we identified during template cleanup so contributors can preserve them when generating tests.

This is a **_starting list_**, not a complete audit of the track or a proposal to normalize or change these exercises.
The linked templates and tests show the **_current_** implementation — the original historical rationale is not known for every adaptation.
See the [test generator guide][generator-guide] for shared macros and generation commands.

## Before Changing a Template

Compare the template, committed tests, solution stub, and any Python-specific instructions before replacing any exercise-specific code with a shared macro.
In particular, read an exercise's `.docs/instructions.append.md`, which often defines the class interface, constructor, argument types, or return values expected.

A cleaner template should preserve the public API, accepted results, exception types, and any message comparisons unless a behavior change is _intentional_.
Changing any of the requirements can potentially break solutions, invalidating **_tens of thousands_** of previously successful submissions.
Please [check the website][track-build-status] for the number of completions before considering a change in requirements.

Keep deliberate behavior changes separate from template cleanup and carefully assess any retesting needs.
For new exercises, follow the `canonical-data` error messages as described in the generator guide rather than copying any legacy exceptions from this document.

## Known Data and Behavior Adaptations

| Exercise | Adaptation to preserve |
| --- | --- |
| Bowling | Error checks accept `Exception` subclasses and a message matching `r".+"`. |
| Circular Buffer | Empty/full operations require custom `BufferEmptyException` and `BufferFullException` types. |
| Dot DSL | Python constructs graphs from tuples instead of parsing DOT text. |
| ETL | Legacy score keys become Python integers rather than JSON strings. |
| Forth | Errors use Python-specific exception classes and a shared stack-underflow message. |
| Grade School | Canonical `add` results are checked through `School.added()` after calls to `add_student()`. |
| Hamming | Error cases require the established message `Strands must be of equal length.`. |
| Line Up | Canonical `format` calls use the Python function `line_up()`. |
| Meetup | Missing fifth weekdays require `MeetupDayException`; successful results are `datetime.date` objects. |
| Paasio | Uses Python file/socket wrappers, mock-based I/O scenarios, and read-only statistics. |
| Pascal's Triangle | Python explicitly asks for recursion and tests recursion-limit overflow. |
| Proverb | Canonical `recite` cases call `proverb(*items, qualifier=...)`. |
| Pythagorean Triplet | Results are lists of lists, with outer ordering ignored. |
| Save the Cow | Uses a custom `GameOverError` and a `GameStatus` enum. |
| Secret Handshake | Canonical integer inputs are converted to binary strings. |
| Simple Linked List | Keeps the canonical singly linked list goal, with Python node/protocol interfaces and `EmptyListException`. |
| Sum of Multiples | Canonical `sum` cases call `sum_of_multiples(limit, multiples)`. |
| Tree Building | Preserves the `Record`/`BuildTree` API, historical tree arrangements, and exact Python errors. |
| Two Bucket | Error checks accept `ValueError` subclasses and a message matching `r".+"`; successful results are tuples. |

## Bowling

The established error check is `self.assertRaisesRegex(Exception, r".+")`.
It accepts subclasses of `Exception` and requires the exception text to match the regular expression, without comparing it with a specific canonical message.

The shared `assert_error` macro checks an exact exception type and an exact message, so substituting it would strengthen the requirements.
Keep the existing check in the [exercise template][bowling-template] unless deliberately changing the behavior and assessing existing solutions.
The [generated tests][bowling-tests] record this broader exception contract.

## Circular Buffer

The [instruction append][circular-buffer-append] asks for custom exceptions when the buffer is empty or full.
The [solution stub][circular-buffer-stub] derives both `BufferEmptyException` and `BufferFullException` from `BufferError`.
The [template][circular-buffer-template] catches `BufferError` and then checks the exact custom exception type and message outside the context manager.
Empty reads require `BufferEmptyException` with `Circular buffer is empty`; writes to a full buffer require `BufferFullException` with `Circular buffer is full`.
The [generated tests][circular-buffer-tests] enforce these distinctions, so replacing both types with a plain `BufferError` would change the contract.

## Dot DSL

Canonical data exercises a parser for DOT text.
The Python exercise instead takes graph descriptions as tuples containing `NODE`, `EDGE`, or `ATTR` constants and constructs `Graph`, `Node`, and `Edge` objects.
The [Python-specific instructions][dot-dsl-instructions] describe this interface.

The [case selection][dot-dsl-selection] retains the canonical empty-graph case and excludes the remaining canonical cases.
The template renders that empty case as `Graph()` rather than parsing its DOT text.
The other Python cases live in [additional-test-cases.json][dot-dsl-data].
Local template macros translate those JSON records into constructor calls and Python constants.

Preserve the Python-specific malformed-input exception types and messages recorded in the local data and tests.
Keep explanations for excluded cases in the `comment` fields of `tests.toml`, because ordinary TOML comments are removed by `configlet sync`.
See the [template][dot-dsl-template] and [generated tests][dot-dsl-tests] when editing the record-to-constructor mapping.
Adopting the canonical parser interface would require a separate exercise/API transition.

## ETL

JSON object keys are strings, so canonical legacy scores arrive as keys such as `"1"` and `"10"`.
The Python exercise expects integer keys such as `1` and `10` in the dictionary passed to `transform()`.
The template renders those score keys as numeric Python literals while retaining the associated letter lists.

Serializing the unmodified `case.input.legacy` with `python_literal` would preserve its string keys and change the function input.
Keep the integer-key adaptation shown in the [template][etl-template] and [generated tests][etl-tests].
This is a data-representation adaptation rather than a different scoring rule.

## Forth

The template maps canonical error descriptions to the Python exercise's exception requirements:

| Canonical error | Python exception | Required message |
| --- | --- | --- |
| `divide by zero` | `ZeroDivisionError` | `divide by zero` |
| Descriptions containing `stack` | `StackUnderflowError` | `Insufficient number of items in stack` |
| Other errors | `ValueError` | The canonical message |

The tests check the exact exception type and compare `str(err.exception.args[0])` with the required message.
The string conversion is part of the existing check; the shared `assert_error` macro compares the argument directly.
The template therefore retains local assertions.

Test method names also retain their group prefix to distinguish repeated case descriptions across operation groups.
Preserve these details in the [template][forth-template] and [generated tests][forth-tests].

## Grade School

Canonical cases use the properties `add`, `grade`, and `roster`.
The Python API constructs a `School`, calls `add_student(name=..., grade=...)` for each input student, and checks canonical `add` results with `school.added()`.
The other cases use `school.grade(...)` or `school.roster()`.
Replacing `added()` with the canonical property name would change the published Python interface.

Keep the distinction between performing additions and retrieving their success results.
The [template][grade-school-template], [generated tests][grade-school-tests], and [solution stub][grade-school-stub] agree on this API.

## Hamming

The Python tests require the exact exception type `ValueError` and the exact message `Strands must be of equal length.` for unequal-length inputs.
Canonical error messages differ, including lowercase text and distinct wording for empty strands.
Using `case.expected.error` directly would change the accepted messages and invalidate ~21k solutions.

The template uses `assert_error` with an explicit message override, preserving both exact type and exact message checks.
See the [template][hamming-template], [generated tests][hamming-tests], and [case selection][hamming-selection] for more information.

## Line Up

Canonical data names the property `format`, while the Python track exposes `line_up(name, number)`.
The template explicitly imports `line_up` and passes a copy of the case with `property="line_up"` to `simple_path`.
Changing the import alone is insufficient because `simple_path` derives its call name from the case property.

Keep this override local to the exercise rather than changing `canonical-data` or editing the shared macro.
See the [template][line-up-template] and [generated tests][line-up-tests] for more information.

## Meetup

The [Python instruction append][meetup-append] adds support for a `fifth` weekday descriptor and requests a custom exception when that weekday does not exist in the month.
The [solution stub][meetup-stub] defines `MeetupDayException` as a subclass of `ValueError`.
The [track-specific data][meetup-data] supplies nonexistent-fifth-weekday cases with the message `That day does not exist.`.

The [template][meetup-template] calls `assert_error` with `exception="MeetupDayException"`.
The [generated tests][meetup-tests] require that exact exception type and compare `err.exception.args[0]` with the exact message.
Substituting the macro's default `ValueError` would change this contract.
Successful calls return `datetime.date` objects; the template converts the expected date strings into `date(year, month, day)` for comparison.

## Paasio

Paasio has upstream instructions and metadata, but no canonical test data.
The [track-only data][paasio-data] and [template][paasio-template] preserve the existing 25 tests and their method order.
Exercise-local file and socket partials retain the Python-specific mock setup and assertion sequences.

The [stub][paasio-stub] provides `MeteredFile` as an `io.BufferedRandom` subclass and `MeteredSocket` as a wrapper around a supplied socket.
The [tests][paasio-tests] check byte and operation counts, read-only statistics, optional read sizes, socket flags, iteration, and context-manager exception behavior.
The [mock fixtures][paasio-fixtures] provide the shared `ZEN` byte content and simulated partial reads/writes without real network access.
Preserve the patched `super` setup for file tests, mock-call checks, exception patterns, and the distinction between requested and transferred bytes.
Changing those expectations is a separate compatibility change.

## Pascal's Triangle

The canonical task asks for rows of Pascal's Triangle without prescribing a recursive implementation.
The [Python instruction append][pascals-triangle-append] explicitly asks students to use `recursion` rather than `loops`.
This is Python-specific teaching guidance, separate from the required triangle output; the instructions ask for `recursion`, but do not prevent a student from choosing another approach.

The [track-specific data][pascals-triangle-data] adds a `solution is recursive` case.
The [template][pascals-triangle-template] renders it as `rows(sys.getrecursionlimit() + 10)`, requiring the exact exception type `RecursionError` and the message prefix `maximum recursion depth exceeded`.
This checks the expected overflow behavior, but it does **not** inspect the implementation to prove that the triangle calculation uses `recursion`.
The local data also adds a negative-row case requiring the exact type `ValueError` and message `number of rows is negative`.

Preserve both checks in the [generated tests][pascals-triangle-tests] during template cleanup.
Changing the `recursion` guidance is a separate teaching decision — removing the overflow assertion would change the current test contract.

## Proverb

Canonical data uses the property `recite` with a list of strings.
The Python tests call `proverb(*input_data, qualifier=...)`, unpacking that list into positional arguments and supplying a keyword qualifier or `None`.
The [instruction append][proverb-append] explains the additional qualifier and suggests practicing argument unpacking.
Preserve the call shape in the [template][proverb-template] and [generated tests][proverb-tests]; a direct call to `recite(strings)` would change the Python API.

## Pythagorean Triplet

The [instruction append][pythagorean-triplet-append] distinguishes mathematical sets from Python's unordered `set` type.
The Python result is a `list` of triplets, each represented by a `list` in ascending order.
The [generated tests][pythagorean-triplet-tests] use `assertCountEqual`, so the order of triplets in the outer list is ignored while each triplet's contents and ordering still matter.
Preserve these collection and comparison semantics in the [template][pythagorean-triplet-template].

## Save the Cow

The [instruction append][save-the-cow-append] requests a custom `GameOverError` when a player continues guessing after the game ends, illustrating a `RuntimeError` subclass with the message `You cannot guess after the game is over.`.
It also asks for an `enum` to represent the game state.
The [tests][save-the-cow-tests] import `GameOverError`, `GameStatus`, and `SaveTheCow`, and compare the returned state with `GameStatus` members.
The [example solution][save-the-cow-example] implements these Python-specific interfaces.

Preserve the custom exception, documented message, and `enum` interface in the [template][save-the-cow-template] and tests.
Using a built-in exception instead of `GameOverError`, or returning raw state strings instead of `GameStatus` members, would change the Python API.

## Secret Handshake

Canonical cases supply an integer in `input.number`.
The [instruction append][secret-handshake-append] explicitly says that Python's `commands()` function receives _binary strings_ instead.
The [template][secret-handshake-template] converts the integer with `plugins.to_binary` and emits a string literal, as shown in the [generated tests][secret-handshake-tests].
Passing the canonical integer directly would change the accepted input type.

## Simple Linked List

The canonical task already asks for a `singly linked list` that can be reversed.
The [Python instruction append][simple-linked-list-append] expands on that goal with a custom `LIFO stack`, diagrams, class guidance, and Python iteration and length protocols.
Asking for a linked implementation is consistent with the canonical task, rather than a change to a different data structure.

There are still Python-specific interface details to preserve.
The [stub][simple-linked-list-stub] and [tests][simple-linked-list-tests] use `len(linked_list)` for counting, iteration and `list(linked_list)` for conversion, and `linked_list.reversed()` to obtain a reversed list.
`head()` returns a node exposing `value()` and `next()`, which the tests use to traverse the linked structure.
Empty `head()` and `pop()` calls require the exact exception type `EmptyListException` and the message `The list is empty.`.

The [template][simple-linked-list-template] uses 11 selected canonical cases and nine [track-specific cases][simple-linked-list-data] to preserve the existing 20 Python methods.
The [exercise adapter][simple-linked-list-adapter] retains their names, ordering, default-constructor calls, and reversal call shapes.
The [case selection][simple-linked-list-selection] excludes `FIFO` alternatives and canonical scenarios that would change the current test sequences.
Adding those scenarios is a separate coverage change.

Treat the `linked-list` explanation as implementation guidance and the tested Python interfaces as compatibility requirements.
Preserve both when editing the exercise, without describing the appends teaching material as a canonical deviation.

## Sum of Multiples

Canonical cases use the property `sum` and input fields `factors` and `limit`.
The Python API is `sum_of_multiples(limit, multiples)`, with the `limit` passed before the `factors`.
The [instruction append][sum-of-multiples-append] also states the input assumptions: non-negative integers and a supplied list of unique `factors` sorted in ascending order.
Preserve the function name and argument order in the [template][sum-of-multiples-template] and [generated tests][sum-of-multiples-tests].

## Tree Building

The Python exercise uses `Record(record_id, parent_id)` objects and `BuildTree(records)` to construct nodes with `node_id` and `children` attributes.
The [template][tree-building-template] combines 11 selected canonical cases with two [local tree cases][tree-building-data], preserving the existing 13 test methods.
The local binary and unbalanced trees have different record arrangements from their canonical counterparts.

The [case selection][tree-building-selection] records those substitutions and excludes three canonical cases that were not implemented in the handwritten suite: a lone root with a parent, a duplicate node, and a duplicate root.
Adding those cases is a separate coverage change requiring compatibility review.
The [exercise adapter][tree-building-adapter] preserves published test names, execution order, and the established Python error messages.
It walks expected tree data breadth-first to retain the existing assertion order.

Preserve the exact `ValueError` checks and messages in the [generated tests][tree-building-tests].
Record construction stays inside `assertRaises` so individual invalid records can be rejected during construction, while tree-wide validation can remain in `BuildTree`.

## Two Bucket

The established error check is `self.assertRaisesRegex(ValueError, r".+")`.
It accepts `ValueError` subclasses and a message matching the regular expression instead of requiring the canonical message `impossible`.
Using the shared `assert_error` macro would introduce exact type and message requirements.

Successful canonical results contain `moves`, `goalBucket`, and `otherBucket` fields.
The Python API returns the tuple `(moves, goal_bucket, other_bucket)`, which the template builds from those fields.
Preserve both the error behavior and the result shape shown in the [template][two-bucket-template] and [generated tests][two-bucket-tests].

## Python class and function interfaces

A canonical property name describes an operation, not necessarily a module-level Python function.
The Python tests may assign part of an `input` to a `constructor` and pass the rest to a `method`, or use `attributes`, `operators`, and `built-ins`.
These are track-specific interface choices; they are not automatically deviations from canonical behavior.
The current canonical instructions do not establish a required class-versus-function design for every exercise below.
Do not infer a historical class-to-function migration solely from a property name or a `class` used by another track.

| Exercise | Python interface to preserve | Supporting sources |
| --- | --- | --- |
| Clock | `Clock(hour, minute)` with string/repr representations, equality, and addition/subtraction of minutes. | [Instructions][clock-append], [stub][clock-stub], [tests][clock-tests] |
| Complex Numbers | `ComplexNumber(real, imaginary)` with attributes, methods, arithmetic operators, and `abs()`. | [Stub][complex-numbers-stub], [tests][complex-numbers-tests] |
| Grade School | `School()` with `add_student()`, `added()`, `grade()`, and `roster()`. | [Instructions][grade-school-append], [stub][grade-school-stub], [tests][grade-school-tests] |
| High Scores | `HighScores(scores)` with a `scores` attribute and methods such as `latest()` and `personal_best()`. | [Stub][high-scores-stub], [tests][high-scores-tests] |
| Kindergarten Garden | `Garden(diagram, students=...)` with a `.plants(student)` method; the tests also construct gardens without an explicit student roster. | [Instructions][kindergarten-garden-append], [stub][kindergarten-garden-stub], [tests][kindergarten-garden-tests] |
| Linked List | A `LinkedList` object with operations such as `push()`, `pop()`, `delete()`, and `len()`. | [Instructions][linked-list-append], [stub][linked-list-stub], [tests][linked-list-tests] |
| Luhn | `Luhn(value).valid()`, rather than a standalone `valid(value)` call. | [Stub][luhn-stub], [tests][luhn-tests] |
| Matrix | `Matrix(string).row(index)` and `.column(index)`. | [Instructions][matrix-append], [stub][matrix-stub], [tests][matrix-tests] |
| Relative Distance | `RelativeDistance(family_tree).degree_of_separation(person_a, person_b)`. | [Instructions][relative-distance-append], [stub][relative-distance-stub], [tests][relative-distance-tests] |
| Simple Linked List | A `LinkedList` object with iteration, `len()`, `head()`, `push()`, `pop()`, and `reversed()`, plus `EmptyListException`. | [Instructions][simple-linked-list-append], [stub][simple-linked-list-stub], [tests][simple-linked-list-tests] |
| Space Age | `SpaceAge(seconds).on_<planet>()`, returning the age rounded to two decimal places. | [Instructions][space-age-append], [stub][space-age-stub], [tests][space-age-tests] |
| Split Second Stopwatch | `Stopwatch(clock)` with a supplied clock callable and the `state`, `current_lap`, `previous_laps`, and `total` attributes. | [Instructions][split-second-stopwatch-append], [stub][split-second-stopwatch-stub], [tests][split-second-stopwatch-tests] |
| Triangle | Module-level `equilateral(sides)`, `isosceles(sides)`, and `scalene(sides)` functions rather than a required `Triangle` object. | [Stub][triangle-stub], [tests][triangle-tests] |

The existing tests establish how these interfaces are called, including details that a partially written stub may not yet express.
If the stub, instructions, and tests disagree, investigate that discrepancy separately instead of silently changing the tests during template cleanup.

## Maintaining this list

When another adaptation is discovered, record the canonical behavior, the Python behavior, and the template or data that implements the mapping.
Link the committed tests and any instructions that explain the public interface.
Record a historical reason or decision link when it is known; distinguish it from a reason inferred from the current code.
Update these notes alongside an intentional compatibility change so they continue to describe the exercised behavior.

[bowling-template]: ../exercises/practice/bowling/.meta/template.j2
[bowling-tests]: ../exercises/practice/bowling/bowling_test.py
[circular-buffer-append]: ../exercises/practice/circular-buffer/.docs/instructions.append.md
[circular-buffer-stub]: ../exercises/practice/circular-buffer/circular_buffer.py
[circular-buffer-template]: ../exercises/practice/circular-buffer/.meta/template.j2
[circular-buffer-tests]: ../exercises/practice/circular-buffer/circular_buffer_test.py
[clock-append]: ../exercises/practice/clock/.docs/instructions.append.md
[clock-stub]: ../exercises/practice/clock/clock.py
[clock-tests]: ../exercises/practice/clock/clock_test.py
[complex-numbers-stub]: ../exercises/practice/complex-numbers/complex_numbers.py
[complex-numbers-tests]: ../exercises/practice/complex-numbers/complex_numbers_test.py
[dot-dsl-data]: ../exercises/practice/dot-dsl/.meta/additional-test-cases.json
[dot-dsl-instructions]: ../exercises/practice/dot-dsl/.docs/instructions.append.md
[dot-dsl-selection]: ../exercises/practice/dot-dsl/.meta/tests.toml
[dot-dsl-template]: ../exercises/practice/dot-dsl/.meta/template.j2
[dot-dsl-tests]: ../exercises/practice/dot-dsl/dot_dsl_test.py
[etl-template]: ../exercises/practice/etl/.meta/template.j2
[etl-tests]: ../exercises/practice/etl/etl_test.py
[forth-template]: ../exercises/practice/forth/.meta/template.j2
[forth-tests]: ../exercises/practice/forth/forth_test.py
[generator-guide]: GENERATOR.md
[grade-school-append]: ../exercises/practice/grade-school/.docs/instructions.append.md
[grade-school-stub]: ../exercises/practice/grade-school/grade_school.py
[grade-school-template]: ../exercises/practice/grade-school/.meta/template.j2
[grade-school-tests]: ../exercises/practice/grade-school/grade_school_test.py
[hamming-selection]: ../exercises/practice/hamming/.meta/tests.toml
[hamming-template]: ../exercises/practice/hamming/.meta/template.j2
[hamming-tests]: ../exercises/practice/hamming/hamming_test.py
[high-scores-stub]: ../exercises/practice/high-scores/high_scores.py
[high-scores-tests]: ../exercises/practice/high-scores/high_scores_test.py
[kindergarten-garden-append]: ../exercises/practice/kindergarten-garden/.docs/instructions.append.md
[kindergarten-garden-stub]: ../exercises/practice/kindergarten-garden/kindergarten_garden.py
[kindergarten-garden-tests]: ../exercises/practice/kindergarten-garden/kindergarten_garden_test.py
[line-up-template]: ../exercises/practice/line-up/.meta/template.j2
[line-up-tests]: ../exercises/practice/line-up/line_up_test.py
[linked-list-append]: ../exercises/practice/linked-list/.docs/instructions.append.md
[linked-list-stub]: ../exercises/practice/linked-list/linked_list.py
[linked-list-tests]: ../exercises/practice/linked-list/linked_list_test.py
[luhn-stub]: ../exercises/practice/luhn/luhn.py
[luhn-tests]: ../exercises/practice/luhn/luhn_test.py
[matrix-append]: ../exercises/practice/matrix/.docs/instructions.append.md
[matrix-stub]: ../exercises/practice/matrix/matrix.py
[matrix-tests]: ../exercises/practice/matrix/matrix_test.py
[meetup-append]: ../exercises/practice/meetup/.docs/instructions.append.md
[meetup-data]: ../exercises/practice/meetup/.meta/additional-test-cases.json
[meetup-stub]: ../exercises/practice/meetup/meetup.py
[meetup-template]: ../exercises/practice/meetup/.meta/template.j2
[meetup-tests]: ../exercises/practice/meetup/meetup_test.py
[paasio-data]: ../exercises/practice/paasio/.meta/track-only-test-data.json
[paasio-fixtures]: ../exercises/practice/paasio/test_utils.py
[paasio-stub]: ../exercises/practice/paasio/paasio.py
[paasio-template]: ../exercises/practice/paasio/.meta/template.j2
[paasio-tests]: ../exercises/practice/paasio/paasio_test.py
[pascals-triangle-append]: ../exercises/practice/pascals-triangle/.docs/instructions.append.md
[pascals-triangle-data]: ../exercises/practice/pascals-triangle/.meta/additional-test-cases.json
[pascals-triangle-template]: ../exercises/practice/pascals-triangle/.meta/template.j2
[pascals-triangle-tests]: ../exercises/practice/pascals-triangle/pascals_triangle_test.py
[proverb-append]: ../exercises/practice/proverb/.docs/instructions.append.md
[proverb-template]: ../exercises/practice/proverb/.meta/template.j2
[proverb-tests]: ../exercises/practice/proverb/proverb_test.py
[pythagorean-triplet-append]: ../exercises/practice/pythagorean-triplet/.docs/instructions.append.md
[pythagorean-triplet-template]: ../exercises/practice/pythagorean-triplet/.meta/template.j2
[pythagorean-triplet-tests]: ../exercises/practice/pythagorean-triplet/pythagorean_triplet_test.py
[relative-distance-append]: ../exercises/practice/relative-distance/.docs/instructions.append.md
[relative-distance-stub]: ../exercises/practice/relative-distance/relative_distance.py
[relative-distance-tests]: ../exercises/practice/relative-distance/relative_distance_test.py
[save-the-cow-append]: ../exercises/practice/save-the-cow/.docs/instructions.append.md
[save-the-cow-example]: ../exercises/practice/save-the-cow/.meta/example.py
[save-the-cow-template]: ../exercises/practice/save-the-cow/.meta/template.j2
[save-the-cow-tests]: ../exercises/practice/save-the-cow/save_the_cow_test.py
[secret-handshake-append]: ../exercises/practice/secret-handshake/.docs/instructions.append.md
[secret-handshake-template]: ../exercises/practice/secret-handshake/.meta/template.j2
[secret-handshake-tests]: ../exercises/practice/secret-handshake/secret_handshake_test.py
[simple-linked-list-adapter]: ../exercises/practice/simple-linked-list/.meta/plugins.py
[simple-linked-list-append]: ../exercises/practice/simple-linked-list/.docs/instructions.append.md
[simple-linked-list-data]: ../exercises/practice/simple-linked-list/.meta/additional-test-cases.json
[simple-linked-list-selection]: ../exercises/practice/simple-linked-list/.meta/tests.toml
[simple-linked-list-stub]: ../exercises/practice/simple-linked-list/simple_linked_list.py
[simple-linked-list-template]: ../exercises/practice/simple-linked-list/.meta/template.j2
[simple-linked-list-tests]: ../exercises/practice/simple-linked-list/simple_linked_list_test.py
[space-age-append]: ../exercises/practice/space-age/.docs/instructions.append.md
[space-age-stub]: ../exercises/practice/space-age/space_age.py
[space-age-tests]: ../exercises/practice/space-age/space_age_test.py
[split-second-stopwatch-append]: ../exercises/practice/split-second-stopwatch/.docs/instructions.append.md
[split-second-stopwatch-stub]: ../exercises/practice/split-second-stopwatch/split_second_stopwatch.py
[split-second-stopwatch-tests]: ../exercises/practice/split-second-stopwatch/split_second_stopwatch_test.py
[sum-of-multiples-append]: ../exercises/practice/sum-of-multiples/.docs/instructions.append.md
[sum-of-multiples-template]: ../exercises/practice/sum-of-multiples/.meta/template.j2
[sum-of-multiples-tests]: ../exercises/practice/sum-of-multiples/sum_of_multiples_test.py
[track-build-status]: https://exercism.org/tracks/python/build
[tree-building-adapter]: ../exercises/practice/tree-building/.meta/plugins.py
[tree-building-data]: ../exercises/practice/tree-building/.meta/additional-test-cases.json
[tree-building-selection]: ../exercises/practice/tree-building/.meta/tests.toml
[tree-building-template]: ../exercises/practice/tree-building/.meta/template.j2
[tree-building-tests]: ../exercises/practice/tree-building/tree_building_test.py
[triangle-stub]: ../exercises/practice/triangle/triangle.py
[triangle-tests]: ../exercises/practice/triangle/triangle_test.py
[two-bucket-template]: ../exercises/practice/two-bucket/.meta/template.j2
[two-bucket-tests]: ../exercises/practice/two-bucket/two_bucket_test.py
