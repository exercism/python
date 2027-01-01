# Introduction

A `str` in Python is an [immutable sequence][text sequence] of [Unicode code points][unicode code points].
These include letters, numbers, punctuation, spaces, emoji, and more.

Strings are _immutable_: their contents cannot be changed in place.
Operations that transform text return a string containing the result, leaving the original unchanged.
To use that result later, assign it to a name or return it from a function.

String literals use single `'` or double `"` quotes, while triple quotes `"""` allow text to span multiple lines.

The `+` operator can concatenate a few strings together.
For larger collections, a better option is [`<str>.join(<iterable>)`][str-join], which efficiently builds one string with a consistent separator between its elements.
You can use [`<str>.split(<separator>)`][str-split] to break a string into a list of smaller strings.

You can access parts of a string using [indexing and slicing][common sequence operations].
Indexing retrieves an individual code point as a string of length 1, while slicing selects a substring.
Indexes start at `0` from the left or `-1` from the right.

Strings also offer multiple additional formatting, assembly, and templating options.

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
