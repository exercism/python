# String Iteration with Dictionary

```python
def count_words(phrase):
    phrase = phrase.lower() + '\n' # Lowercase the phrase and add a line feed to it.
    word_counts = {}
    new_word = ''

    for pos, value in enumerate(phrase): # enumerate() hands back both index and value
        if value.isalpha() or value.isdigit():
            new_word += value
        elif new_word and value == "'" and phrase[pos + 1].isalpha():
            new_word += value
        elif new_word:
            word_counts[new_word] = word_counts.get(new_word, 0) + 1
            new_word = ''

    return word_counts
```

This approach begins by lowercasing the input phrase and appending a line feed character (`\n`) to the phrase as a kind of [sentinel value][sentinel-value] (although any invalid character would technically work here).

Next, the solution uses the built-in [`enumerate()`][builtin-enumerate] function to iterate over each _code point_ in the phrase, building up `new_word`.

~~~~exercism/note
Though this does work for all inputs that the exercise tests, it is much harder to add support for other locales to this approach than the others, due to it iterating over each _code point_, which does not always represent a whole _character_ in [Unicode][unicode].
This is further complicated by the fact that what a "word" is can vary by language.

Since Python does not have a built-in module for handling such things, it would either need to be manually implemented or a third-party library would have to be used.
If you do need to handle non-ASCII characters, using a different approach would greatly simplify the implementation.

[unicode]: https://docs.python.org/3/howto/unicode.html
~~~~

Inside the loop, this solution first tests if the code point is alphabetic or is a digit.
If so, the code point is appended to `new_word`.
Otherwise, if the code point is an apostrophe, it is appended to `new_word` only if it would _not_ be the first or last code point in the word.

If the code point is any other value (including `\n`), it is discarded and the word count of `new_word` is incremented by 1 if `new_word` is not empty.
Then `new_word` is reset to an empty string so the next word can be accumulated.

When the loop reaches the `\n` at the end of the phrase, it will finish the previous word (if there is one), then break out of the loop.
Due to `and` [short-circuiting][short-circuiting], `phrase[pos + 1]` is never accessed when `pos` is the end of the input, so there is no chance of an [`IndexError`][exception-indexerror] arising.

Once the loop ends, the accumulated `word_counts` dictionary is returned.

~~~~exercism/note
Though the above solution uses [`dict.get()`][dict-get] to insert and increment the word counts, either [`dict.setdefault()`][dict-setdefault] or an `if`/`else` construct could be used instead.
See [this section for more detail][dict-get-vs-dict-setdefault].

[dict-get-vs-dict-setdefault]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-replace-with-dict#h-dictget-vs-dictsetdefault
[dict-get]: https://docs.python.org/3/builtins/stdtypes.html#dict.get
[dict-setdefault]: https://docs.python.org/3/builtins/stdtypes.html#dict.setdefault
~~~~


## Variation 1

Alternatively, instead of accumulating `new_word` using string concatenation, the word could be directly fetched from the `phrase` by tracking the starting position of the word:

```python
from itertools import chain


def count_words(phrase):
    phrase = phrase.lower()
    word_counts = {}
    word_start_pos = 0

    for pos, value in enumerate(chain(phrase, ' ')):
        if value.isalnum():
            continue

        if pos > word_start_pos:
            if value == "'" and phrase[min(pos + 1, len(phrase) - 1)].isalpha():
                continue
            new_word = phrase[word_start_pos : pos]
            word_counts[new_word] = word_counts.get(new_word, 0) + 1

        word_start_pos = pos + 1

    return word_counts
```

This variant of the approach starts similarly to the previous one, but rather than appending an invalid character to the end of `phrase`, it uses [`chain()`][itertools-chain] from the [`itertools` module][itertools-module] to efficiently make the loop have the required extra iteration.

Inside the loop, this solution first checks if the code point is alphanumeric.
If it is, `word_start_pos` is left unchanged and the loop [`continue`s][continue-statement] to the next iteration.

Otherwise, if the current `pos` is greater than `word_start_pos`, it is considered to be the end of the word unless the code point is an apostrophe and the next code point in `phrase` (if it exists) is alphabetic.
(Since the trailing invalid character was not actually added to `phrase`, the builtin [`min()`][builtin-min] function has to be used to prevent an `IndexError` when the last code point is an apostrophe.)

If the current position is found to be the end of the word, the `new_word` is then retrieved from `phrase` using [string slicing][slicing].
Then, the word count of `new_word` is incremented by 1 (`new_word` is never empty here, as `pos` being greater then `word_start_pos` means that the slice will always be at least one code point long).

At the end of the loop, regardless of if the position was the end of a word or not, the next `word_start_pos` is set to the current `pos` plus 1.
This means that the `word_start_pos` will keep getting pushed one code point forward until an alphanumeric code point is encountered, and the `continue` skips the rest of the loop.

Just like the previous solution, after the loop ends, the `word_counts` dictionary is returned.


[builtin-enumerate]: https://docs.python.org/3/builtins/functions.html#enumerate
[builtin-min]: https://docs.python.org/3/builtins/functions.html#min
[continue-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-continue-statement
[exception-indexerror]: https://docs.python.org/3/builtins/exceptions.html#IndexError
[itertools-chain]: https://docs.python.org/3/library/itertools.html#itertools.chain
[itertools-module]: https://docs.python.org/3/library/itertools.html#module-itertools
[sentinel-value]: https://en.wikipedia.org/wiki/Sentinel_value
[short-circuiting]: https://www.pythonmorsels.com/short-circuit-evaluation/
[slicing]: https://docs.python.org/3/reference/expressions.html#slicings
