# About

A `str` in Python is an [immutable sequence][text sequence] of [Unicode code points][unicode code points].
These may include letters, diacritical marks, positioning characters, numbers, currency symbols, emoji, punctuation, space, line break characters, and more.

For a deep dive on what information a string encodes (or, _"how does a computer know how to translate zeroes and ones into letters?"_), [this blog post is enduringly helpful][joel-on-text].

The Python docs also provide a very detailed [unicode HOWTO][unicode how-to] that discusses Python's support for the Unicode specification in the `str`, `bytes` and `re` modules, considerations for locales, and some common issues with encoding and translation.

Strings implement all [common sequence operations][common sequence operations] and can be iterated through using `for item in <str>` or `for index, item in enumerate(<str>)` syntax.
 Individual code points (_strings of length 1_) can be referenced by `0-based index` number from the left, or `-1-based index` number from the right.

Strings can be concatenated with `<str> + <other str>` or `<str>.join(<iterable>)` and split via `<str>.split(<separator>)`.
They also offer multiple additional formatting, assembly, and templating options.

## Construction

A `str` literal can be declared using single `'` or double `"` quotes.
The escape `\` character is available as needed.

```python

>>> single_quoted = 'These allow "double quoting" without "escape" characters.'

>>> double_quoted = "These allow embedded 'single quoting', so you don't have to use an 'escape' character."
```

Multi-line strings are declared with `'''` or `"""`.
They can incorporate whitespace and newline (`\n`) characters.

```python
>>> triple_quoted = """Line breaks inside triple quotes
... are included in the string."""
>>> print(triple_quoted)
Line breaks inside triple quotes
are included in the string.
```

Triple-quoted strings are often also used for [docstrings][docstrings], which document functions, classes, and modules.

## Converting Objects to Strings

The [`str(<object>)` constructor][str-constructor] can be used to create/coerce strings from other objects:

```python
>>> my_number = 42
>>> str(my_number)
'42'
```

While the `str(<object>)` constructor can be used to coerce/convert strings, it _**will not iterate**_ or unpack an object.
This is different from the behavior of constructors for other data types such as `list()`, `set()`, `dict()`, or `tuple()`, and can have surprising results.

```python
>>> numbers = [1,3,5,7]
>>> str(numbers)
'[1, 3, 5, 7]'
```

## Accessing Elements

Code points within a `str` can be referenced by `0-based index` number from the left:

```python
>>> creative = '창의적인'

>>> creative[0]
'창'

>>> creative[2]
'적'

>>> creative[3]
'인'

```

Indexing also works from the right, starting with a `-1-based index`:

```python
>>> creative = '창의적인'

>>> creative[-4]
'창'

>>> creative[-2]
'적'

>>> creative[-1]
'인'

```

There is no separate “character” or "rune" type in Python, so indexing a string produces a new `str` of **length 1**:

```python

>>> website = "exercism"
>>> type(website[0])
<class 'str'>

>>> len(website[0])
1

>>> website[0] == website[0:1] == 'e'
True
```

## Slicing

Substrings can be selected via _slice notation_, using [`<str>[<start>:<stop>:<step>]`][common sequence operations] to produce a new string.
Results exclude the `stop` index.
With a positive step, omitting `start` begins at index `0`, and omitting `stop` continues to the end of the string.

```python
>>> moon_and_stars = '🌟🌟🌙🌟🌟⭐'

>>> moon_and_stars[1:4]
'🌟🌙🌟'

>>> moon_and_stars[:3]
'🌟🌟🌙'

>>> moon_and_stars[3:]
'🌟🌟⭐'

>>> moon_and_stars[:-1]
'🌟🌟🌙🌟🌟'

>>> moon_and_stars[:-3]
'🌟🌟🌙'
```

## Splitting Strings

Strings can also be broken into smaller strings via [`<str>.split(<separator>)`][str-split], which will return a `list` of substrings.
Using `<str>.split()` without any arguments will split the string on whitespace.

```python
>>> cat_ipsum = "Destroy house in 5 seconds command the hooman."
>>> cat_ipsum.split()
['Destroy', 'house', 'in', '5', 'seconds', 'command', 'the', 'hooman.']


>>> cat_words = "feline, four-footed, ferocious, furry"
>>> cat_words.split(',')
['feline', ' four-footed', ' ferocious', ' furry']


>>> colors = """red,
... orange,
... green,
... purple,
... yellow"""

>>> colors.split(',\n')
['red', 'orange', 'green', 'purple', 'yellow']
```

## Concatenating Strings

Strings can be concatenated using the `+` operator.
The `+` operator is useful for combining a few strings, but only a few.
And repeatedly concatenating strings in a loop can be inefficient because each addition may copy the growing string.

```python
>>> language = "Ukrainian"
>>> number = "nine"
>>> word = "дев'ять"

>>> sentence = word + " " + "means" + " " + number + " in " + language + "."

>>> print(sentence)
дев'ять means nine in Ukrainian.
```

## Joining Strings

If a `list`, `tuple`, `set` or other collection of individual strings needs to be combined into a single `str`, [`<str>.join(<iterable>)`][str-join] is a better option:

```python
# str.join() makes a new string from the iterables elements.
>>> chickens = ["hen", "egg", "rooster"] # Lists are iterable.
>>> ' '.join(chickens)
'hen egg rooster'

# Any string can be used as the joining element.
>>> ' :: '.join(chickens)
'hen :: egg :: rooster'

>>> ' 🌿 '.join(chickens)
'hen 🌿 egg 🌿 rooster'


# Any iterable can be used as input.
>>> flowers = ("rose", "daisy", "carnation")  # Tuples are iterable.
>>> '*-*'.join(flowers)
'rose*-*daisy*-*carnation'

>>> phrase = "This is my string"  # Strings are iterable, but be careful!
>>> '..'.join(phrase)
'T..h..i..s.. ..i..s.. ..m..y.. ..s..t..r..i..n..g'


# Separators are inserted **between** elements, but can be any string (including spaces).
# This can be exploited for interesting effects.
>>> under_words = ['under', 'current', 'sea', 'pin', 'dog', 'lay']
>>> separator = ' ⤴️ under' # Note the leading space, but no trailing space.
>>> separator.join(under_words)
'under ⤴️ undercurrent ⤴️ undersea ⤴️ underpin ⤴️ underdog ⤴️ underlay'

# The separator can be composed different ways, as long as the result is a string.
>>> upper_words = ['upper', 'crust', 'case', 'classmen', 'most', 'cut']
>>> separator = ' 🌟 ' + upper_words[0] # This becomes one string, similar to ' ⤴️ under'.
>>> separator.join(upper_words)
'upper 🌟 uppercrust 🌟 uppercase 🌟 upperclassmen 🌟 uppermost 🌟 uppercut'
```

Sets can also be joined, but their iteration order is not guaranteed.
Use an ordered collection when the order of the joined text matters.

## Iteration

Strings support all [common sequence operations][common sequence operations].
Individual code points can be iterated through in a loop via `for item in <str>`.
Indexes _with_ items can be iterated through in a loop via `for index, item in enumerate(<str>)`.

```python

>>> exercise = 'လေ့ကျင့်'

# Note that there are more code points than perceived glyphs or characters.
# Care should be used when iterating over languages that use
# combining characters, or when dealing with emoji.
>>> for code_point in exercise:
...    print(code_point)
...
လ
ေ
့
က
ျ
င
်
့

# Using enumerate will give both the value and index position of each element.
>>> for index, code_point in enumerate(exercise):
...    print(index, ": ", code_point)
...
0 :  လ
1 :  ေ
2 :  ့
3 :  က
4 :  ျ
5 :  င
6 :  ်
7 :  ့
```

## String Methods

Python provides a rich set of [string methods][str-methods] that can assist with searching, cleaning, splitting, transforming, translating, and many other operations.
A selection of these methods are covered in another exercise.

## Formatting

Python also provides a rich set of tools for [formatting][str-formatting] and [templating][template-strings] strings, as well as more sophisticated text processing through the [re (_regular expressions_)][re], [difflib (_sequence comparison_)][difflib], and [textwrap][textwrap] modules.
For a great introduction to string formatting in Python, see [this post at Real Python][real python string formatting].
 For an introduction to string methods, see [Strings and Character Data in Python][strings and characters] at the same site.

## Related Types and Encodings

In addition to `str` (a _text_ sequence), Python has corresponding [binary sequence types][binary sequence types] summarized under [binary data services][binary data services] -- `bytes` (a _binary_ sequence), `bytearray`, and `memoryview` for the efficient storage and handling of binary data.
Additionally, [Streams][streams] allow sending and receiving binary data over a network connection without using callbacks.

[binary data services]: https://docs.python.org/3/library/binary.html#binaryservices
[binary sequence types]: https://docs.python.org/3/library/stdtypes.html#binaryseq
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[difflib]: https://docs.python.org/3/library/difflib.html
[docstrings]: https://docs.python.org/3/glossary.html#term-docstring
[joel-on-text]: https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/
[re]: https://docs.python.org/3/library/re.html
[real python string formatting]: https://realpython.com/python-string-formatting/
[str-constructor]: https://docs.python.org/3/library/stdtypes.html#str
[str-formatting]: https://docs.python.org/3/library/string.html#custom-string-formatting
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
[streams]: https://docs.python.org/3/library/asyncio-stream.html#streams
[strings and characters]: https://realpython.com/python-strings/
[template-strings]: https://docs.python.org/3/library/string.html#template-strings
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[textwrap]: https://docs.python.org/3/library/textwrap.html
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
[unicode how-to]: https://docs.python.org/3/howto/unicode.html
