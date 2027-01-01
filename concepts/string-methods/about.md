# String Methods

A `str` is an [immutable sequence][text sequence] of [Unicode code points][unicode code points].
Python provides [string methods][str-methods] for searching, cleaning, transforming, translating, and many other operations.
Strings are immutable, so these methods leave the original string unchanged.
Methods that transform text return a string containing the result, while others return information such as `True` or `False`.

Some of the more commonly used `str` methods include:

- Checking for prefixes/suffixes with `<str>.startswith(<substr>)` and `<str>.endswith(<substr>)`
- Altering string casing with methods like `<str>.title()`, `<str>.upper()`/`<str>.lower()`, and `<str>.swapcase()`
- Removing leading or trailing characters from a string using `<str>.strip(<chars>)`, `<str>.lstrip(<chars>)`, or `<str>.rstrip(<chars>)`
- Replacing substrings with the `<str>.replace(<old>, <new>)` method

[`<str>.endswith(<suffix>)`][str-endswith] returns `True` if the string ends with `<suffix>`, `False` otherwise.

```python
>>> 'My heart breaks. 💔'.endswith('💔')
True

>>> 'cheerfulness'.endswith('ness')
True

# Punctuation is part of the string, so needs to be included in any endswith match.
>>> 'Do you want to 💃?'.endswith('💃')
False

>>> 'The quick brown fox jumped over the lazy dog.'.endswith('dog')
False
```

[`<str>.title()`][str-title] returns a string with the first cased character of each word capitalized and the remaining cased characters made lowercase.
It uses Unicode casing rules and a language-independent definition of a word, rather than the computer's locale or a language-specific title style.
Languages without uppercase and lowercase characters are left unchanged.

```python
>>> man_in_hat_th = 'ผู้ชายใส่หมวก'
>>> man_in_hat_ru = 'мужчина в шляпе'
>>> man_in_hat_ko = '모자를 쓴 남자'
>>> man_in_hat_en = 'the man in the hat.'

>>> man_in_hat_th.title()
'ผู้ชายใส่หมวก'

>>> man_in_hat_ru.title()
'Мужчина В Шляпе'

>>> man_in_hat_ko.title()
'모자를 쓴 남자'

>>> man_in_hat_en.title()
'The Man In The Hat.'
```

[`<str>.strip(<chars>)`][str-strip] returns a copy of the `str` with leading and trailing `<chars>` removed.
The code points specified in `<chars>` are not a prefix or suffix - **all combinations** of the code points will be removed starting from **both ends** of the string.
 If nothing is specified for `<chars>`, all combinations of whitespace code points will be removed.
 If only left-side or right-side removal is wanted, `<str>.lstrip(<chars>)` and `<str>.rstrip(<chars>)` can be used.

```python
# This will remove "https://", because it can be formed from "/stph:".
>>> 'https://unicode.org/emoji/'.strip('/stph:')
'unicode.org/emoji'

# Removal of all whitespace from both ends of the str.
>>> '   🐪🐪🐪🌟🐪🐪🐪   '.strip()
'🐪🐪🐪🌟🐪🐪🐪'

>>> justification = 'оправдание'
>>> justification.strip('еина')
'оправд'

# Prefix and suffix in one step.
>>> 'unaddressed'.strip('dnue')
'address'

>>> '  unaddressed  '.strip('dnue ')
'address'
```

[`<str>.replace(<substring>, <replacement substring>)`][str-replace] returns a copy of the string with all occurrences of `<substring>` replaced with `<replacement substring>`.

The quote used below is from [The Hunting of the Snark][The Hunting of the Snark] by [Lewis Carroll][Lewis Carroll]

```python
# The Hunting of the Snark, by Lewis Carroll
>>> quote = '''
... "Just the place for a Snark!" the Bellman cried,
...    As he landed his crew with care;
... Supporting each man on the top of the tide
...    By a finger entwined in his hair.
...
... "Just the place for a Snark! I have said it twice:
...    That alone should encourage the crew.
... Just the place for a Snark! I have said it thrice:
...    What I tell you three times is true."
... '''

>>> quote.replace('Snark', '🐲')
'\n"Just the place for a 🐲!" the Bellman cried,\n   As he landed his crew with care;\nSupporting each man on the top of the tide\n   By a finger entwined in his hair.\n\n"Just the place for a 🐲! I have said it twice:\n   That alone should encourage the crew.\nJust the place for a 🐲! I have said it thrice:\n   What I tell you three times is true."\n'

>>> 'bookkeeper'.replace('kk', 'k k')
'book keeper'
```

## Removing Prefixes and Suffixes

Use `<str>.removeprefix(<prefix>)` or `<str>.removesuffix(<suffix>)` to remove a complete prefix or suffix, rather than stripping a set of individual characters.

[`<str>.removeprefix(<prefix>)`][removeprefix] returns the string without the specified prefix.
If the prefix is absent, the string is returned unchanged.

```python
# removing a prefix
>>> 'TestHook'.removeprefix('Test')
'Hook'
>>> 'bookkeeper'.removeprefix('book')
'keeper'
```

[`<str>.removesuffix(<suffix>)`][removesuffix] returns the string without the specified suffix.
If the suffix is absent or empty, the string is returned unchanged.

```python
# removing a suffix
>>> 'TestHook'.removesuffix('Hook')
'Test'
>>> 'bookkeeper'.removesuffix('keeper')
'book'
```

For more examples and methods the [informal tutorial][informal tutorial] is a nice jumping-off point.
[How to Unicode][howto unicode] in the Python docs offers great detail on Unicode, encoding, bytes, and other technical considerations for working with strings in Python.

Python also supports regular expressions via the `re` module, which will be covered in a future concept.

[howto unicode]: https://docs.python.org/3/howto/unicode.html
[informal tutorial]: https://docs.python.org/3/tutorial/introduction.html#strings
[Lewis Carroll]: https://www.poetryfoundation.org/poets/lewis-carroll
[removeprefix]: https://docs.python.org/3/library/stdtypes.html#str.removeprefix
[removesuffix]: https://docs.python.org/3/library/stdtypes.html#str.removesuffix
[str-endswith]: https://docs.python.org/3/library/stdtypes.html#str.endswith
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[str-replace]: https://docs.python.org/3/library/stdtypes.html#str.replace
[str-strip]: https://docs.python.org/3/library/stdtypes.html#str.strip
[str-title]: https://docs.python.org/3/library/stdtypes.html#str.title
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[The Hunting of the Snark]: https://www.poetryfoundation.org/poems/43909/the-hunting-of-the-snark
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
