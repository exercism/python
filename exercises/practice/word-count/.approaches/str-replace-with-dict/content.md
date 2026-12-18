# String Replace with Mutable Dictionary

```python
IGNORE = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'

def count_words(phrase):
    words = (phrase.replace(',', ' ')
                   .replace('_', ' ')
                   .lower()
                   .split()) # Returns a list, ready for further processing.

    counts = {} # <-- note this is a mutable dict.
    
    for word in words:
        word = word.strip(IGNORE)
        if word:
            counts[word] = counts.get(word, 0) + 1

    return counts
```

This approach begins by replacing commas and underscores with spaces, as then the phrase can be cleanly split into words with [`str.split()`][str-split].
The phrase is then lowercased and split into a word list for further processing.

The solution then loops through the word list and uses [`str.strip()`][str-strip] with the `IGNORE` string to remove unwanted punctuation.
(Using [`string.punctuation`][string-punctuation] instead of `IGNORE` would work as well.)
Whitespace does not need to be stripped in this step, as `str.split()` with no arguments already splits the input on all sequences of whitespace.

If there is a word left after the `str.strip()` operation, one occurrence of that word is recorded in the `counts` dictionary.


## `dict.get()` vs `dict.setdefault()`

Although the above solution uses [`dict.get()`][dict-get] to insert and increment the word counts, [`dict.setdefault()`][dict-setdefault] would work as well:

```python
counts[word] = counts.setdefault(word, 0) + 1
```

Although `dict.get()` would likely be preferred for readability here, `dict.setdefault()` should be used instead in performance-critical code, as it is typically faster.
(However, `dict.setdefault()` can be slower when the default value is expensive to calculate, as it always evaluates the value even when it is not needed.)

Another alternative would be to break the operation up into two statements:

```python
counts.setdefault(word, 0)
counts[word] += 1
```

This works because unlike `dict.get()` that only returns the default value when the key is not present, `dict.setdefault()` also sets the missing key's value in the dictionary to the default value.
(For more information on `dict.get()` versus `dict.setdefault()`, see [this Stack Overflow post][stackoverflow-get-vs-setdefault].)

Lastly, an `if`/`else` construct or a [conditional expression][conditional-expression] could be used as well:

```python
if word in counts:
    counts[word] += 1
else:
    counts[word] = 1

### OR ###

counts[word] = counts[word] + 1 if word in counts else 1
```

Although these may outperform the alternatives in some situations, the first version is much less concise and the second is not very readable.
If performance is really that critical, you are likely better off using a [`defaultdict`][collections-defaultdict] from the [`collections` module][collections-module].
(See the [`str.replace()` with collections approach][approach-str-replace-with-collections] for more detail.)

[approach-str-replace-with-collections]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-replace-with-collections#h-variation-1
[collections-defaultdict]: https://docs.python.org/3/library/collections.html#collections.defaultdict
[collections-module]: https://docs.python.org/3/library/collections.html
[conditional-expression]: https://docs.python.org/3/reference/expressions.html#conditional-expressions
[dict-get]: https://docs.python.org/3/builtins/stdtypes.html#dict.get
[dict-setdefault]: https://docs.python.org/3/builtins/stdtypes.html#dict.setdefault
[stackoverflow-get-vs-setdefault]: https://stackoverflow.com/questions/7423428/python-dict-get-vs-setdefault
[string-punctuation]: https://docs.python.org/3/library/string.html#string.punctuation
[str-split]: https://docs.python.org/3/builtins/stdtypes.html#str.split
[str-strip]: https://docs.python.org/3/builtins/stdtypes.html#str.strip
