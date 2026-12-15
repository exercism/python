# Instructions append

## Enum

This exercise expects you to use an [Enum][enum] to track the game state.
For more about enumerations, see the [Basic Tutorial][basic-tutorial] in the Python documentation.


## Customizing and Raising Exceptions

Sometimes it is necessary to both [customize] and [`raise`][raise-tutorial] exceptions in your code.
When you do this, you should always include a **meaningful error message** to indicate what the source of the error is.
This makes your code more readable and helps significantly with debugging.

Custom exceptions can be created through new exception classes (see [`classes`][classes]) for more detail.) that are typically subclasses of [`Exception`][exception].

For situations where you know the error source will be a derivative of a certain exception type, you can choose to inherit from one of the [`built in error types`][builtin-exceptions] under the _Exception_ class.
When raising the error, you should still include a meaningful message.

This particular exercise requires that you create a _custom exception_ to be [raised][raise-statement]/"thrown" when the game has ended but the player tries to continue playing.
The tests will only pass if you customize appropriate exceptions, `raise` those exceptions, and include appropriate error messages.
Check the test file carefully for the expected message.

To customize a `built-in exception`, create a `class` that inherits from that exception.
When raising the custom exception with a message, write the message as an argument to the `exception` type:

```python
# When player tries to play, but the game is already over.
raise ValueError("You cannot guess after the game is over.")
```

```python
# subclassing the built-in RuntimeError to create GameOverError
class GameOverError(RuntimeError):
    """Exception raised when you try to guess but the game is over.

    message: explanation of the error.

    """


# raising a GameOverError
raise GameOverError("You cannot guess after the game is over.")
```

[builtin-exceptions]: https://docs.python.org/3/library/exceptions.html#base-classes
[basic-tutorial]: https://docs.python.org/3/howto/enum.html#enum-basic-tutorial
[classes]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[customize]: https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions
[enum]: https://docs.python.org/3/library/enum.html
[exception]: https://docs.python.org/3/library/exceptions.html#Exception
[raise-tutorial]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
