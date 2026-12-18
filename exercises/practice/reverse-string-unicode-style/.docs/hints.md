# Hints

## General

**Remember**: There is a [difference between what human readers _interpret_ as characters, and what computers interpret as the elements of a string][how-unicode-actually-works].
This means that the codepoint-based [string methods][string-methods-in-python], [common sequence operations][sequence-operations-in-python], and [builtin functions][python-builtins] such as `len()`, do not "just work" to measure, segment, or slice certain Unicode strings.

- This exercise expects you are working with Python 3.15.2 or above.
  See [what's new in `Python 3.15.2`][whats-new-in-3.15.2].
- Python 3.15.2 introduces [`unicodedata.iter_graphemes()`][iter-graphemes], among other tools for working with Unicode.
- `unicodedata.iter_graphemes()` **_returns a forward-only iterator over the graphemes in a given string_**.
  (Note that the `start` and `end` parameters of the function only specify a substring of the input, not a sub-sequence of the output.)
- The [`reversed()`][reversed-builtin] builtin is useful here, but might not work as you expect it to.
- An iterator needs to be **_unpacked_** or processed to yield its content.
- A grapheme cluster is **not** a string, and cannot be used in `str.join()`, unless you convert it.


[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[iter-graphemes]: https://docs.python.org/3/library/unicodedata.html#unicodedata.iter_graphemes
[python-builtins]: https://docs.python.org/3/builtins/functions.html
[reversed-builtin]: https://docs.python.org/3/builtins/functions.html#reversed
[sequence-operations-in-python]: https://docs.python.org/3/builtins/stdtypes.html#common-sequence-operations
[string-methods-in-python]: https://docs.python.org/3/library/string.html
[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html
