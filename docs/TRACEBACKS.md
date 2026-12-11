# Reading and Troubleshooting Stack Traces in Python

## Frame Object

When a function is called, a frame object is created to hold the local variables and arguments passed into that function.
When the function returns, the frame object is destroyed.
When function `first` is called within function `second`, function `first`'s values are put into a frame object, which is then placed on top of function `second`'s frame object on the call stack.

## Call Stack

The call stack is a collection of frame objects for all currently active functions.
If function `apple` has called `orange` and `orange` has called `banana`, then the frame objects for all three functions (_`apple`, `orange`, and `banana`_) will be on the call stack.
Once function`banana` returns, its frame object will be popped off the call stack and only the frame objects for functions `apple` and `orange` will remain.

## Traceback

A Traceback is a report of all the frame objects on the call stack at a specific time.
When a Python program encounters an unhandled exception, it will automatically print the exception message and a Traceback.
The Traceback will show where the exception was raised and what functions were called leading up to it.

## How to Read a Traceback

A `ValueError` is a common exception.

The following is an example of a `ValueError` resulting from trying to assign two variables on the left from only one value on the right:

```python
>>> first, second = [1]
Traceback (most recent call last):
File <stdin>, line 1, in <module>
    first, second = [1]
ValueError: not enough values to unpack (expected 2, got 1)

```

Tracebacks are organized with the most recent call last in the chain, so the place to start reading is at the bottom.
By reading upwards from the final line, we can see how the error was reached:

```python
# Code with an error input into the Python REPL.
>>> def saddle_points(matrix):              # <-- <python-input-1>
...     if not matrix:
...         return []
...     if any(len(row) != len(matrix[0]) for row in matrix):
...         raise ValueError("irregular matrix")
...     else:
...         row_maxima = {
...             (index, eindex, element)
...             for index, row in enumerate(matrix, start=1)
...             for index, element in       # <-- index should be "eindex"
...             enumerate(row, start=1)
...             if max(row) == element
...         }
...         column_minima = {
...             (eindex, index, element)
...             for index, col in enumerate(zip(*matrix), start=1)
...             for eindex, element in enumerate(col, start=1)
...             if min(col) == element
...         }
...         return [{'row': item[0], 'column': item[1]} for item in row_maxima & column_minima]

>>> saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]]) # <-- <python-input-2>


# Stack trace after calling the function with the error
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]]) # <-- This can't run due to the error.
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<python-input-1>", line 9, in saddle_points # <-- place where the error is in the code.
    row_maxima = {(index, eindex, element) for index, row in
                          ^^^^^^
NameError: name 'eindex' is not defined # <-- type of error (because of the typo, there is no eindex to iterate over).
```

Working backwards from the bottom, we see that the call where the exception happened is on line 9 in the `saddle_points` function.
We got there by calling `saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]])`, interpreted as "line 1" of `<python-input-2>` - the second `>>>` line (_`<python-input-1>` is the `saddle_points` function definition in the REPL._).

## Common Exceptions

Python defines over 60 [built-in exception classes][exception-hierarchy].
Here is a brief overview of some of the more common exceptions and what they indicate.

### `SyntaxError`

Python raises a `SyntaxError` when it is unable to understand the code due to invalid syntax.
For example, there may be an open parenthesis without a matching closing parenthesis.


<details>
<summary>Click here for a code example.</summary>


Running this code:

```python
def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
        raise ValueError("Strands must be of equal length." # <-- This line is missing its closing parenthesis.
```

will result in a stack trace similar to this when tests are run on the site (_note the message on the final line_):

```
  .usr.local.lib.python3.15.site-packages._pytest.python.py:528: in importtestmodule
    mod = import_path(
.usr.local.lib.python3.15.site-packages._pytest.pathlib.py:640: in import_path
    importlib.import_module(module_name)
.usr.local.lib.python3.15.importlib.__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1389: in _gcd_import
    ???
<frozen importlib._bootstrap>:1353: in _find_and_load
    ???
<frozen importlib._bootstrap>:1249: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:857: in _load_unlocked
    ???
.usr.local.lib.python3.15.site-packages._pytest.assertion.rewrite.py:185: in exec_module
    exec(co, module.__dict__)
.mnt.exercism-iteration.hamming_test.py:7: in <module> # <-- Actual error starts here. The text above is the code blocked by the error.
    from hamming import (
E     File ".mnt.exercism-iteration.hamming.py", line 10 # <-- Line where the error happened.
E       raise ValueError("Strands must be of equal length."
E                       ^
E   SyntaxError: '(' was never closed # <-- Type of error.
```


</details>


### `AssertionError`

Python raises an `AssertionError` when an [`assert`][assert] statement fails.
`assert` [should not be used for input validation][uses-and-abuses-of-assert].

<details>
<summary>Click here for a code example.</summary>


Running this code:

```python
def distance(strand_a, strand_b):
    assert len(strand_a) == len(strand_b) # <-- This raises an AssertionError. "assert" should not be used like this.


distance("ab", "abc")
```

will result in a stack trace similar to this (_note the message on the final line_):

```
Traceback (most recent call last):
  File "<python-input-0>", line 5, in <module> # <-- Call that caused the error.
    distance("ab", "abc")
    ~~~~~~~~^^^^^^^^^^^^^
  File "<python-input-0>", line 2, in distance # <-- Line where the error occured
    assert len(strand_a) == len(strand_b)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError # <-- The error (raised by the incorrect line).
```


</details>

For more details on assert, this [assert tutorial][assert-tutorial] is pretty helpful.


### `AttributeError`

An `AttributeError` is raised when code (or a unit test) tries to access the `attribute` of an `objec`t but that `object` has no such `attribute`.
For example, `AttributeError` would be raised if a unit test expected a Robot `object` to have a direction `attribute`, but when it tried to access `robot.direction`, it did not exist.

This could also indicate a typo, such as using `"Hello".lowercase()` when the correct syntax is `"Hello".lower()`.
`"Hello".lowercase()` raises `AttributeError: 'str' object has no attribute 'lowercase'`.


<details>
<summary>Click here for a Robot class example.</summary>


Running this code:

```python
class Robot:
    def __init__(): # <-- Note that there is no self.direction listed in this method.
        self.position = (0, 0) 
        self.orientation = 'SW'

robby = Robot()
robby.direction
```

will result in a stack trace similar to this (_note the message on the final line_):

```
Traceback (most recent call last):
  File "<python-input-1>", line 12, in <module>
    robby.direction
AttributeError: type object 'Robot' has no attribute 'direction'
```


</details>


<details>
<summary>Click here for a string example.</summary>


Running this code:

```python
def distance(strand_a, strand_b):
    if strand_a.lowercase() == strand_b:
        return 0


distance("ab", "abc")
```

will result in a stack trace similar to this (_note the message on the final line_):

```
    def distance(strand_a, strand_b):
>       if strand_a.lowercase() == strand_b:
E       AttributeError: 'str' object has no attribute 'lowercase'
```


</details>



### `ImportError`

An `ImportError` is raised when code tries to import something, but Python is unable to do so.
For example, a unit test for `acronym` does `from acronym import abbreviate`, but the `acronym.py` solution file misspells the function name as "abreviate".


<details>
<summary>Click here for a code example</summary>

```python
def abreviate(to_abbreviate): # <-- Misspelled function name.  The tests are looking for "abbreviate".
    phrase = to_abbreviate.replace("_", " ").replace("-", " ").upper().split()
    acronym = reduce(lambda start, word: start + word[0], phrase, "") 
    
    return acronym
```


Running the `acronym.py` file on the site without the proper function name would result in the following error (_note the message on in the final line_):

```text
We received the following error when we ran your code:

 ImportError while importing test module '.mnt.exercism-iteration.acronym_test.py'.
Hint: make sure your test modules.packages have valid Python names.
Traceback:
.usr.local.lib.python3.15.importlib.__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.mnt.exercism-iteration.acronym_test.py:7: in <module>
    from acronym import (
E   ImportError: cannot import name 'abbreviate' from 'acronym' (.mnt.exercism-iteration.acronym.py). Did you mean: 'abreviate'?
```


</details>


### `IndexError`

Python raises an `IndexError` when an invalid index is used to look up a value in a sequence.
This often indicates that the index is not computed properly and is often an off-by-one error.


<details>
<summary>Click here for a code example</summary>


Consider the following code:

```python
def distance(strand_a, strand_b):
    same = 0
    for number in range(len(strand_a)):
        if strand_a[number] == strand_b[number]:
            same += 1
    return same


distance("abc", "ab")  # <-- Note the first strand is longer than the second strand.
```


Running that code will result in an error similar to this one (_note the last line_):


```
Traceback (most recent call last):
  File "<python-input-2>", line 9, in <module>
    distance("abc", "ab")  # <-- Note the first strand is longer than the second strand.
    ~~~~~~~~^^^^^^^^^^^^^
  File "<python-input-2>", line 4, in distance
    if strand_a[number] == strand_b[number]:
                           ~~~~~~~~^^^^^^^^
IndexError: string index out of range # <-- Strand b doesn't have an index 2.
```


</details>


### `KeyError`

Similar to `IndexError`, this exception is raised when using a key to look up a dictionary value but the key is not set in the dictionary.


<details>
<summary>Click here for a code example</summary>


Consider the following code.

```python
def to_rna(dna_letter):
    translation = {"G": "C", "C": "G", "A": "U", "T": "A"}
    return translation[dna_letter]


print(to_rna("Q"))  # <-- Note, "Q" is not in the translation dictionary.
```


Running that code will result in an error similar to this one (_note the last line_):


```
Traceback (most recent call last):
  File "<python-input-3>", line 6, in <module>
    print(to_rna("Q"))  # <-- Note, "Q" is not in the translation dictionary.
          ~~~~~~^^^^^
  File "<python-input-3>", line 3, in to_rna
    return translation[dna_letter]
           ~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'Q' # <-- No 'Q' key found in the translation dict.
```

</details>


### `TypeError`

Typically, a `TypeError` is raised when the wrong type of data is passed to a function or used in an operation.
For example, passing a `list` to a function that is expecting to operate on a `string`.



<details>
<summary>Click here for a code example</summary>


Consider the following code.

```python
def hello(name):  # <-- This function expects a string.
    return 'Hello, ' + name + '!' # <-- It is using string concatenation.


print(hello(100))  # <-- 100 is a number.  You cannot concatenate a string to a number.
```

Running that code will result in an error similar to this one (_note the last line_):

```
Traceback (most recent call last):
  File "<python-input-6>", line 5, in <module>
    print(hello(100))  # <-- 100 is a number.  You cannot concatenate a string to a number.
          ~~~~~^^^^^
  File "<python-input-6>", line 2, in hello
    return 'Hello, ' + name + '!' # <-- It is using string concatenation.
           ~~~~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str # <-- Concatenation is not supported between str and int. 
```


</details>


### `ValueError`

A `ValueError` is usually raised when an invalid value is passed to a function.


<details>
<summary>Click here for a code example</summary>


Note, "real" [square roots][square-root] only exist for positive numbers and zero.
Calling `math.sqrt(-1)` will raise `ValueError` since `-1`  and other negative numbers are not valid values for a square root.
In (_mathematical_) technical terms, `sqrt(-1)` is not [in the domain of Real Numbers][imaginary-numbers].


```python
import math

math.sqrt(-1)
```

Running that code will result in an error similar to this one  (_note the last line_):

```
Traceback (most recent call last):
  File "<python-input-7>", line 3, in <module>
    math.sqrt(-1)
    ~~~~~~~~~^^^^
ValueError: expected a nonnegative input, got -1.0
```


</details>


## Using `print()`

Sometimes an error is not being raised, but a value is not what is expected.
This can be especially perplexing if the value is the result of a chain of calculations.
When this happens, it can be helpful to look at the value at each step of the chain to find which step isn't behaving as expected.
[`print()`][print] can be used to output the value to the console.
The following is an example of a function that doesn't return an expected value:

```python
def halve_and_quadruple(num): # <-- The intent is to pass an integer, and get an integer back.
    return (num / 2) * 4
```

When the function above is passed `5`, the expected value is `8`, but instead it returns `10.0`.
To troubleshoot, the calculation is broken up so that the value can be inspected at every step:


```python
def halve_and_quadruple(num):
    print(num)           # <-- Verify the number in is what is expected.  Prints 5.
    print(num / 2)       # <-- We'd like this to be an int, but this prints 2.5! We've found our mistake.
    print((num / 2) * 4) # <-- This makes sense, since 2.5 x 4 = 10.0.
    return (num / 2) * 4
```

What the `print()` calls reveal is that we used `/` (_[division always returns a float][division-operator]_) when we should have used `//` (_the [floor division operator][floor-division-operator]_).


## Logging

The [logging module][logging-module] can be used similarly to `print()`, but is much more powerful.
What is logged can be configured by the logging severity (e.g., `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.)
A call to the `logging.error` function can pass `True` to the `exc_info` parameter, which will additionally log the stack trace out for you.
By configuring multiple handlers, logging can write to more than one place with the same logging function.

The details are too much to go into in this document, but you can find good tutorials for the module:

- [Basics tutorial][basic-logging-tutorial]
- [Advanced tutorial][advanced-logging-tutorial]
- [Recipies and strategies][logging-cookbook]
- [Building a decorator for fun and profit][logging-decorator] (paid article)

Following is a quick example of logging printed output to the console:

```python
import logging

logging.basicConfig(level=logging.INFO) # <-- Configures minimum logging level as INFO.

def halve_and_quadruple(num): 
    logging.info(f" num == {num}")
    return (num // 2) * 4
    
print(halve_and_quadruple(5))
```

The level is configured as `INFO` because the default level is `WARNING`.
Running this will result in the following console output:

```python
INFO:root: num == 5
8
```

For a persistent log, the logger can be configured to write to a file:

```python
import logging


logging.basicConfig(filename='example.log', level=logging.INFO) # <-- Configures the output file name to example.log and the minimum logging level as INFO.

def halve_and_quadruple(num):
    logging.info(f" num == {num}") # <-- Prints INFO:root: num == 5 to the example.log file.
    return (num // 2) * 4
```

`print(halve_and_quadruple(5))` will then write `INFO:root: num == 5` to the `example.log` file.


## assert

[`assert`][assert] is a statement which should always evaluate to `True` unless there is a bug in the program.
When an `assert` evaluates to `False` it will raise an [`AssertionError`][AssertionError].
The Traceback for the `AssertionError` can include an optional message that is part of the `assert` statement.
Although a message is optional, it is good practice to always include one in the `assert` definition.

The following is an example of using `assert`:

```python
>>> def int_division(dividend, divisor):
...     assert divisor != 0, "divisor must not be 0"
...     return dividend // divisor
...
>>> print(int_division(2, 1))
2
>>> print(int_division(2, 0))
Traceback (most recent call last):
  File <stdin>, line 7, in <module>
    print(int_division(2, 0))
          ^^^^^^^^^^^^^^^^^^
  File <stdin>, line 2, in int_division
    assert divisor != 0, "divisor must not be 0"
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: divisor must not be 0
```

If we start reading the Traceback at the bottom (_as we should_) we quickly see the problem is that `0` should not be passed as the `divisor`.

`assert` can also be used to test that a value is of the expected type:

```python
>>> import numbers
...
...
... def int_division(dividend, divisor):
...     assert divisor != 0, "divisor must not be 0"
...     assert isinstance(divisor, numbers.Number), "divisor must be a number"
...     return dividend // divisor
...
>>> print(int_division(2, 1))
2
>>> print(int_division(2, '0'))

Traceback (most recent call last):
  File <stdin>, line 11, in <module>
    print(int_division(2, '0'))
          ^^^^^^^^^^^^^^^^^^^^
  File <stdin>, line 6, in int_division
    assert isinstance(divisor, numbers.Number), "divisor must be a number"
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: divisor must be a number
```

Once a bug is identified, the `assert` should be replaced with proper error handling.
This is because all `assert` statements can be disabled through running Python with the `-O` or `-OO` options, or from setting the `PYTHONOPTIMIZE` environment variable to `1` or `2`.
Setting `PYTHONOPTIMIZE` to `1` is equivalent to running Python with the `-O` option, which disables assertions.
Setting `PYTHONOPTIMIZE` to `2` is equivalent to running Python with the `-OO` option, which both disables assertions and removes docstrings from the bytcode.
Reducing bytecode is one way to make the code run faster.


## Python Debugger

Python has a builtin debugger, [pdb][pdb].
It can be used to step through code line-by-line and inspect variables.
You can also set breakpoints with it.

For details and tips see:

- [pdb module][pdb]
- [pdb at Real Python][pdb-real-python]
- [ipdb: an enhanced pdb][ipdb-betterstack]
- [pdb and pytest][pdb-pytest-capital-one]

[advanced-logging-tutorial]: https://docs.python.org/3/howto/logging.html#logging-advanced-tutorial
[assert-tutorial]: https://dbader.org/blog/python-assert-tutorial
[assert]: https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement
[assertionerror]: https://www.geeksforgeeks.org/python-assertion-error/
[basic-logging-tutorial]: https://docs.python.org/3/howto/logging.html#basic-logging-tutorial
[division-operator]: https://docs.python.org/3/tutorial/introduction.html#numbers
[exception-hierarchy]: https://docs.python.org/3/library/exceptions.html#exception-hierarchy
[floor-division-operator]: https://docs.python.org/3/glossary.html#term-floor-division
[imaginary-numbers]: https://en.wikipedia.org/wiki/Imaginary_unit#Terminology
[ipdb-betterstack]: https://betterstack.com/community/guides/scaling-python/python-debugging/
[logging-cookbook]: https://docs.python.org/3/howto/logging-cookbook.html#logging-cookbook
[logging-decorator]: https://www.pythonpapers.com/p/python-101-creating-a-logging-decorator
[logging-module]: https://docs.python.org/3/library/logging.html#module-logging
[pdb-pytest-capital-one]: https://www.capitalone.com/tech/software-engineering/how-to-use-python-debugger-pdb/
[pdb-real-python]: https://realpython.com/python-debugging-pdb/
[pdb]: https://docs.python.org/3/library/pdb.html#module-pdb
[print]: https://docs.python.org/3/builtins/functions.html#print
[square-root]: https://en.wikipedia.org/wiki/Square_root
[uses-and-abuses-of-assert]: https://nocomplexity.com/stop-using-assert/
