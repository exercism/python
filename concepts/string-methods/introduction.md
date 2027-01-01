# Introduction

A `str` in Python is an [immutable sequence][text sequence] of [Unicode code points][unicode code points].
You have already used strings to store and access text.
Python's [string methods][str methods] provide additional ways to search, clean, and transform that text.

Some of the more commonly used `str` methods include:

- Checking for prefixes/suffixes with `<str>.startswith(<substr>)` and `<str>.endswith(<substr>)`
- Altering string casing with methods like `<str>.title()`, `<str>.upper()`/`<str>.lower()`, and `<str>.swapcase()`
- Removing leading or trailing characters from a string using `<str>.strip(<chars>)`, `<str>.lstrip(<chars>)`, or `<str>.rstrip(<chars>)`
- Replacing substrings with the `<str>.replace(<old>, <new>)` method

Strings are _immutable_, so calling a method does not change the original string.
Methods such as `title()`, `strip()`, and `replace()` return strings containing their results.
Others return information about the string: for example, `endswith()` returns `True` or `False`.
To use a method's result later, return it or assign it to a name.

[str methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
