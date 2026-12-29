# Instructions Append

## How this Exercise is Implemented in Python

`jigsaw_data(puzzle)` should accept a `dict` containing the known puzzle details and return a `dict` containing all seven fields listed above.
Use the key `aspect_ratio` for aspect ratio, which is represented as a **_floating-point number_**.
Missing fields will be omitted from the input `dict`.

For example:

```python
>>> jigsaw_data({"rows": 3, "columns": 4})
{'pieces': 12, 'border': 10, 'inside': 2, 'rows': 3, 'columns': 4, 'aspect_ratio': 1.3333333333333333, 'format': 'landscape'}
```

The order of the `dict`'s fields does not matter.
The tests allow an absolute difference of up to `0.0000001` in the aspect ratio.

## Exception Messages

You should [raise a `ValueError`][value-error] with a **meaningful message** when the supplied details do not determine a unique puzzle:

- If more than one puzzle fits the supplied details, raise `ValueError("Insufficient data")`.
- If no puzzle fits all the supplied details, raise `ValueError("Contradictory data")`.

For example, a puzzle cannot have three rows, four columns, and thirteen pieces:

```python
raise ValueError("Contradictory data")
```

The tests will check exact error messages, so review the expected results carefully.

[value-error]: https://docs.python.org/3/library/exceptions.html#ValueError
