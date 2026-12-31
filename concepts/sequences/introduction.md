# Introduction

Strings, lists, and tuples belong to a wider family of types called [sequences][sequence-types].
A sequence is an ordered, indexable collection — each element has a position, but the elements need not be sorted.
Python's `bytes`, `bytearray`, and `range` types are sequences too.

These types provide a common interface for familiar operations:

- Indexing selects an element by position.
- Slicing selects a subsequence using `sequence[start:stop:step]`.
- Iteration visits elements in order, with `enumerate()` providing their indexes by default.
- Membership checks, `len()`, `.count()`, and `.index()` let us inspect their contents and positions.

Indexes start at `0`, and negative indexes count from the end, starting at `-1`.
A slice includes its start and excludes its stop.
A slice step controls how far and in which direction to move between positions.

Some sequences are mutable: lists and `bytearray` objects support changes in place, including [slice assignment][mutable-sequences].
Strings, tuples, bytes, and ranges are immutable.
To represent a change to an immutable sequence, we build a replacement sequence — the original remains unchanged.

A function that relies on the shared interface can accept several sequence types without separate implementations for each.
The important question is which operations the function needs — and whether its inputs provide that interface.

[mutable-sequences]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[sequence-types]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
