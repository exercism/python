# Introduction

Strings, lists, and tuples belong to a wider family of types called [sequences][sequence-types].
A sequence is an ordered, indexable collection — each element has a position, but the elements need not be sorted.
Python's `bytes`, `bytearray`, and `range` types are sequences too.

## Shared Operations Across Types

A function can work with several sequence types when it relies on operations they share.
The useful question is which behavior the function needs, rather than which particular type it receives.

Indexing returns an element, while slicing selects a subsequence.
For lists, tuples, and strings, the slice has the same type as the input.
Searching for a value with `.index()` instead returns its integer position.
These operations provide different results, even when they work with the same data.

A tuple of color names illustrates the difference between selecting an element and selecting a subsequence:

```python
>>> colors = ("red", "green", "blue")
>>> colors[1]
'green'
>>> colors[1:2]
('green',)
```

The slice still returns a tuple, even though it contains just one element.

## Positions and Sections

A few reminders from earlier exercises will help:

- Positions start at `0`, and negative indexes count from the end, starting at `-1`.
- The `.index(value)` method finds the first matching position in a list, tuple, or string.
- Slice notation is `sequence[start:stop:step]`, with an included start and an excluded stop.
- A slice's step determines the spacing and direction of the selected elements.
- Omitted slice boundaries depend on the direction of travel.

## Integer Elements in Bytes

A [bytes object][bytes-type] is a sequence of integers from `0` to `255`.
Unlike a string, indexing or iterating over bytes gives integers rather than one-character strings:

```python
>>> values = bytes([1, 0, 2])
>>> values[0]
1
>>> list(values)
[1, 0, 2]
```

The list above shows the integer values you would receive when iterating over the bytes object.
Keep the elements' types in mind when choosing how to use them — an integer can identify a position in another sequence.

[bytes-type]: https://docs.python.org/3/library/stdtypes.html#bytes
[sequence-types]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
