# Introduction

A `str` in Python is an [immutable sequence][text sequence] of [Unicode code points][unicode code points].
These include letters, numbers, punctuation, spaces, emoji, and more.
Strings are _immutable_: operations that transform text leave the original string unchanged and return a string containing the result.

## Writing Strings

A string literal uses single `'` or double `"` quotes.
Choose either style, and use a backslash `\` to [escape][escape-sequences] a quote when needed.

```python
>>> single_quoted = 'The cat said "hello".'
>>> double_quoted = "The cat's bowl is empty."
>>> escaped = 'The cat\'s bowl is empty.'
```

Triple quotes, `'''` or `"""`, allow a string to span multiple lines.
Line breaks and other whitespace inside the quotes are part of the string.

```python
>>> message = """Feed the cat.
... Then refill her water."""
>>> print(message)
Feed the cat.
Then refill her water.
```

## Combining Strings

The `+` operator concatenates several strings into one string.

```python
>>> "kitty" + "cat" + " nap"
'kittycat nap'
```

The `+` operator is convenient for combining a few strings.
For larger collections, [`<str>.join(<iterable>)`][str-join] is a better option.
It efficiently builds one string with a consistent separator _between_ the elements.
The separator can itself be a string you build with other operations.

```python
>>> words = ["cat", "nap", "time"]
>>> " 🌟 ".join(words)
'cat 🌟 nap 🌟 time'

>>> steps = ["mix", "bake", "cool", "eat!"]
>>> separator = " -> " + "then "
>>> separator.join(steps)
'mix -> then bake -> then cool -> then eat!'
```

## Accessing Parts of a String

Use [indexing][common sequence operations] to retrieve an individual code point as a string of length 1.
A code point is not always a whole displayed character — some letters and emoji are made from several code points.
Indexes start at `0` from the left or `-1` from the right.

```python
>>> word = "catnap"
>>> word[0]
'c'

>>> word[-1]
'p'
```

A [slice][slicing] selects a substring using `<str>[start:stop]`.
The `start` index is included and the `stop` index is excluded.
With the default step, leaving out `start` selects from the beginning, and leaving out `stop` selects through the end:

```python
>>> word = "catnap"
>>> word[:3]
'cat'

>>> word[3:]
'nap'

>>> word[:-1]
'catna'
```

## Splitting Strings

[`<str>.split(<separator>)`][str-split] returns a list of smaller strings.
Without an argument, it splits on whitespace.
You can then index the resulting list to retrieve a word.

```python
>>> sentence = "The cat is napping."
>>> sentence.split()
['The', 'cat', 'is', 'napping.']

>>> sentence.split()[-1]
'napping.'
```

A specified separator can contain multiple characters, and the whole separator is matched.

```python
>>> "feline, furry, ferocious".split(", ")
['feline', 'furry', 'ferocious']
```

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[escape-sequences]: https://docs.python.org/3/reference/lexical_analysis.html#escape-sequences
[slicing]: https://docs.python.org/3/reference/expressions.html#slicings
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
