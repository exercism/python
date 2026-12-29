# Instructions Append

## Working With Bytes

Both `transmit_sequence(message)` and `decode_message(message)` should receive a Python [`bytes` object][bytes] and return a `bytes` object.
A `bytes` object is an immutable sequence of integers from `0` to `255` — indexing or iterating over it produces _integer byte values_.
The tests use [`bytes.fromhex()`][bytes-fromhex] to construct `byte` objects from hexadecimal notation.

For example, the message from the instructions can be constructed and transmitted like this:

```python
>>> message = bytes([0xC0, 0x01, 0xC0, 0xDE])
>>> transmit_sequence(message) == bytes([0xC0, 0x00, 0x71, 0x1B, 0xE1])
True
```

## Exception Messages

Sometimes it is necessary to [raise an exception][raise-an-exception].
When you do so, make sure to include a meaningful error message to indicate the source of the problem.

This exercise requires `decode_message()` to raise a [`ValueError`][value-error] with the message `"wrong parity"` if any received byte has an odd number of `1` bits.
The tests check both the exception type and the exact message.

Use the [raise statement][raise-statement] with the message as its argument:

```python
# A received byte such as 0x07 has three 1 bits, so its parity is wrong.
raise ValueError("wrong parity")
```

[bytes]: https://docs.python.org/3/library/stdtypes.html#bytes
[bytes-fromhex]: https://docs.python.org/3/library/stdtypes.html#bytes.fromhex
[raise-an-exception]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[value-error]: https://docs.python.org/3/library/exceptions.html#ValueError
