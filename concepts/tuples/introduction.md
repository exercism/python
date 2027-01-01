# Introduction

A [tuple][tuple] is an _immutable_ collection of items in _sequence_.

Like most collections (_see the built-ins [`list`][list], [`dict`][dict] and [`set`][set]_), `tuples` can hold any (or multiple) data type(s) — including other `tuples`.
The elements of a tuple can be iterated over using the `for item in <tuple>` construct.
If both element index and value are needed, `for index, item in enumerate(<tuple>)` can be used.

Like any [sequence][sequence], elements within `tuples` can be accessed via _bracket notation_ using a `0-based index` number from the left or a `-1-based index` number from the right.
Tuples support all [common sequence operations][common sequence operations], including selecting elements with _slice notation_.
Being _immutable_, `tuples` **do not** support [mutable sequence operations][mutable sequence operations].

The commas — not the parentheses — make a nonempty tuple literal.
Parentheses usually make the grouping clearer, while an empty tuple is written `()`.

A tuple's structure is fixed, but any mutable objects it contains can still be changed.

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[sequence]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
