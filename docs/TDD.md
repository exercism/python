# Test-Driven Development

Test-driven development ([TDD][TDD]) refers to a style of programming where tests are written to guide the implementation (_coding_) of the program.

One or more tests (_particularly [unit tests][unit tests]_) are written first.
These tests are intended to cover one aspect of the program's behavior, which may be as small as a single function or method.
Writing the tests is a way to transform program requirements and general architecture into specific code (_an implementation_):

1.  The tests are run, and they should fail - because the code hasn't been implemented.
2.  Code is written, and the tests are run again.
3.  If the tests pass, then implementing the behavior is done...for now.
4.  If the tests _don't_ pass, the code is debugged and the tests are run again.
5.  More tests are (potentially) written to cover cases not originally thought of.
6.  The cycle of testing and coding is repeated until all necessary tests are added and pass, at which point the implementation for that aspect of the program's behavior is done...for now.


## Refactoring

Although it is sometimes called ['refactoring'][refactoring] to modify code to get it to pass the tests, this process is only considered 'refactoring' if it _improves the design of the code_.
Simple debugging without improving the program design is not refactoring.

The following is an example of debugging without refactoring:

```python
# A function intended to return x added to y.
# x and y are bad parameter names, but we ignore that for now.
def add(x, y):
    # used multiply operator by mistake. It fails the tests.
    return x * y

# Function corrected. It passes the tests. It has been debugged, but not refactored.
def add(x, y):
    return x + y
```


The following is an example of refactoring, and then debugging:

```python

# Function name and parameter names are modified to something more meaningful. This is refactoring.
def lot_inventory(old_cars, new_cars):
    # Introduced multiply operator by mistake. It fails the tests. This is why we test.
    return old_cars * new_cars

# Function corrected. It passes the tests. This is debugging.
def lot_inventory(old_cars, new_cars):
    return old_cars + new_cars

```

## TDD and Python on Exercism

Exercism's Python track utilizes TDD methodology in its exercises.
Unlike 'classic' TDD, the tests are already written.
For practice exercises, the tests may be viewed by the student in the UI to gather a more detailed understanding of what is required for a solution to pass:

![Exercise header with the 'tests' tab selected](img/exercise_header_with_tests.png)

A solution stub may also be provided to the student.


## Troubleshooting a Failed Test on Exercism in the Web Editor

When one or more tests fail for a Python solution, the corresponding task(s) or tests will be listed.
The first failing test area will be expanded and its header will look something like:

![The 'results' tab in the online editor, with a '14 tests passed' section collapsed and a '6 tests failed' section expanded. The first failing test's details are expanded.](img/ui_test_failures.png)

`MatchingBrackets` indicates the exercise and `paired square brackets` indicates the failing test.
Clicking the `⌄` will collapse the test, so we can look at others, but for now we will stick with this test.

Input data and expected result data may be shown in the code section (_this is more common with learning exercises_).
At the bottom, in the `Test Failure` section, the specific reason why this test failed is shown.
For a practice exercise, it looks something like this:

```
AssertionError: False != True
```

In this particular case, it indicates that the returned value of `False` did not equal the expected value of `True`.
The solution failed to detect that "[]" was a matched pair.

If we look at the solution code for `is_paired`, we notice that the "[" bracket is missing from bracket_map:

```python
def is_paired(input_string):
    bracket_map = {"]": "", "}": "{", ")": "("} # <-- "[" is missing here
    tracking = []

    for element in input_string:
        if element in bracket_map.values():
            tracking.append(element)
        if element in bracket_map:
            if not tracking or (tracking.pop() != bracket_map[element]):
                return False
    return True if not tracking else False
```

If we replace the empty string in `bracket_map` with "[" and run the tests again, the tests for `Test 1` will pass.
If one or more tests remain failing, the above process is repeated with each failed test until all the tests pass.

### Learning Exercise Differences

Learning exercises (_also known as concept exercises, or syllabus tree exercises_) do not have tests visible in the editor and they group tests by _tasks_.
Test failures look something like this:


![The 'results' tab in the online editor, with the passed first task collapsed and the failed second task expanded. The details of the first failed test within the second task is expanded.](img/concept_exercise_test_failure.png)


Note that the _task_ the failed test is associated with is highlighted and open.
Underneath, passed and failed tests for the task are listed, with the first failed test opened.

`Task 2 Determine the Power output range` is the task, `MeltdownMitigation` is the exercise, and `reactor efficiency [variation #1]` is the test.
Clicking the `-` will collapse the task, and clicking `⌄` will collapse the test.

Here, the `code run` section lists all the test data for all the test variations, as well as the test code run against the solution.
The `Test Failure` section notes the specific reason why this test failed.
Note that it is more verbose than the failures in the practice exercises:


![AssertionError: 'black' != 'green': Called reactor_efficiency(10, 1000, 10000). The function returned black, but the test expected green as the return value.](img/concept_test_failure_message.png)

Debugging proceeds as it does for practice exercises.
Here, there is an incorrect value in the `reactor_efficiency` function:

```python
def reactor_efficiency(voltage, current, theoretical_max_power):
    """Assess reactor efficiency zone."""
    
    generated_power = voltage * current
    percentage_range = (generated_power / theoretical_max_power) * 100

    match percentage_range:
        case percentage_range if 80 <= percentage_range <= 90: # <-- this is 90, but should be 100
            return 'green'
        case percentage_range if 60 <= percentage_range < 80:
            return 'orange'
        case percentage_range if 30 <= percentage_range < 60:
            return 'red'
        case _:
            return 'black'
```

Changing the line `case percentage_range if 80 <= percentage_range <= 90:` to `case percentage_range if 80 <= percentage_range <= 100:`, and rerunning the tests will pass the tests and solve `Task 2`.


## After All the Tests Pass

Congratulations!
All the tests have passed.
_What next?_
The solution could be published right away.
Or, now that the code works, if you would like to refactor it for any reason, you can modify the code and submit another iteration.
If you think the code could be better, but you don't know _how it could be better_, you can request mentoring for your solution.
If a mentor is available, they may contact you with ideas for other approaches or techniques to use in your solution.
When publishing your solution, you can allow comments and other students may take the opportunity to post reviews or ask questions.


## Optimizing for Performance

Although ["Premature optimization is the root of all evil"][premature] (_attributed to both [Tony Hoare][Hoare] and [Donald Knuth][knuth]_), there does come a time when, even though the solution _works_, it needs to be more performant.
One of those times may be when the solution passes some tests but times out for others.

It can be helpful to know exactly how much time a piece of code is taking.
The [timeit][timeit] module can be used to time code execution down to very small durations.
The `timeit` function can take up to five arguments: `timeit.timeit(stmt='pass', setup='pass', timer=<default timer>, number=1000000, globals=None)`.
For detailed information on `timeit` see [`timeit`: Python interface][timeit-python-interface] and [Mouse vs Python: How to time small pieces of Python code with timeit][python-library-timeit].

The following is an example of using `timeit` to see how long it takes to determine if a sentence contains all English vowels:

```python
import timeit

# run one million times
loops = 1_000_000

# first positional argument is for stmt
# second positional argument is for setup
# third (named) argument is for number
print(timeit.timeit("""has_all_vowels('Another piggy digs up the truffles.')""",
                    """
VOWELS = 'AEIOU'

def has_all_vowels(sentence):
    return all(letter in sentence.casefold() for letter in VOWELS)
""", number=loops) / loops)
```

Running the code a million times took an average `4.965089999896008e-07` seconds per call (about `497` nanoseconds per call).

The following example is to see if taking the `casefold` call out of the list comprehension saves any time:

```python
import timeit

loops = 1_000_000

print(timeit.timeit("""has_all_vowels('Another piggy digs up the truffles.')""",
                    """

VOWELS = 'AEIOU'

def has_all_vowels(sentence):
    sentence = sentence.casefold()
    return all(letter in sentence for letter in VOWELS)
""", number=loops) / loops)
```

Running the code a million times took an average `4.923898000270128e-07` seconds per call (about `492` nanoseconds per call.)
So, taking the `casefold` out of the list comprehension saved about `5` nanoseconds per call, or about `5` milliseconds total for a million calls.

[cProfile][cprofile] and [Tachyon][tachyon] can also be used to profile code; however, cProfile is not as granular, since it only goes down to millisecond durations, and Tachyon is a statistical profiler that only takes periodic snapshots.

Neither is recommended for code snippets or functions the way `timeit` is.

[Hoare]: https://en.wikipedia.org/wiki/Tony_Hoare
[Knuth]: https://en.wikipedia.org/wiki/Donald_Knuth
[TDD]: https://agilealliance.org/glossary/tdd
[cprofile]: https://machinelearningplus.com/python/cprofile-how-to-profile-your-python-code/
[premature]: https://softwareengineering.stackexchange.com/questions/80084/is-premature-optimization-really-the-root-of-all-evil/80092#80092
[python-library-timeit]: https://blog.pythonlibrary.org/2014/01/30/how-to-time-small-pieces-of-python-code-with-timeit/
[refactoring]: https://agilealliance.org/glossary/refactoring
[tachyon]: https://docs.python.org/3/library/profiling.sampling.html
[timeit-python-interface]: https://docs.python.org/3/library/timeit.html#python-interface
[timeit]: https://docs.python.org/3/library/timeit.html
[unit tests]: https://agilealliance.org/glossary/unit-test
