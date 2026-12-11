# Instructions append

## Enum

This exercise expects you to use an [Enum][enum] to track the game state.
For more about enumerations, see the [Basic Tutorial][basic-tutorial] in the Python documentation.


## Exception messages

Sometimes it is necessary to [raise an exception](https://docs.python.org/3/tutorial/errors.html#raising-exceptions). When you do this, you should always include a **meaningful error message** to indicate what the source of the error is. This makes your code more readable and helps significantly with debugging.
For situations where you know that the error source will be a certain type, you can choose to raise one of the [built in error types](https://docs.python.org/3/library/exceptions.html#base-classes), but should still include a meaningful message.

This particular exercise requires that you use the [raise statement](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) to "throw" a `ValueError` when the game has ended but the player tries to continue playing. The tests will only pass if you both `raise` the `exception` and include a message with it.
Check the test file carefully for the expected message.

To raise a `ValueError` with a message, write the message as an argument to the `exception` type:

```python
# When player tries to play, but the game is already over.
raise ValueError("You cannot guess after the game is over.")
```

[basic-tutorial]: https://docs.python.org/3/howto/enum.html#enum-basic-tutorial
[enum]: https://docs.python.org/3/library/enum.html
