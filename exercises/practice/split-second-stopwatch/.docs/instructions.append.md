# Instructions append


## How this exercise is implemented for the Python track


The tests for this exercise expect that your stopwatch will be implemented in a Stopwatch `class`.
If you are unfamiliar with classes in Python, [concept:python/classes](), [classes][classes in python] (_from the Python docs_), and the [Python documentation tutorial][classes-tutorial] are good places to start.


Your `Stopwatch` constructor should accept a test-supplied `clock()` callable that will return the current time in seconds.
This `clock()` can advance without waiting, and you can call it whenever your stopwatch needs the current time.
`clock()` readings have an arbitrary starting point, so you should calculate the elapsed time using the difference between readings.


## Object Properties in Python

The tests will be calling the following properties for your Stopwatch object:

- state
- current_lap
- previous_laps
- total

Object properties can be implemented in a variety of ways.
For one easy method using a decorator, see [`@propery`][at-property].
Check the expected return types carefully by reviewing the tests.


## Exception messages

Sometimes it is necessary to [raise an exception][raise-an-exception].
When you do this, you should always include a **meaningful error message** to indicate what the source of the error is.
This makes your code more readable and helps significantly with debugging.
For situations where you know that the error source will be a certain type, you can choose to raise one of the [built in error types][built-in-errors], but should still include a meaningful message.


This particular exercise requires that you use the [raise statement][raise-statement] to "throw" a `RuntimeError` if the stopwatch receives a command that is not compatible with its current state.
The tests will only pass if you both `raise` the `exception` and include an accurate message with it.
**Please note**: The message needed is different for each scenario, even though the same _error type_ is being raised.
Check the tests carefully and match the messages.


To raise a [`RuntimeError`][runtime-error] with a message, write the message as an argument to the `exception` type:

```python
# if the operation is start, but the state is "running".
raise RuntimeError("cannot start an already running stopwatch")

# if the operation is stop, but the state is "stopped".
raise RuntimeError("cannot stop a stopwatch that is not running")
```

[built-in-errors]: https://docs.python.org/3/library/exceptions.html#base-classes
[classes-tutorial]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[raise-an-exception]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[classes in python]: https://docs.python.org/3/tutorial/classes.html
[at-property]: https://docs.python.org/3/builtins/functions.html#property
[runtime-error]: https://docs.python.org/3/builtins/exceptions.html#RuntimeError
