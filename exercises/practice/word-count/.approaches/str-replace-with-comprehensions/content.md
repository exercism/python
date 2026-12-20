# String Replace with Comprehensions

```python
IGNORE = '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'

def count_words(phrase):
    cleaned = (phrase.replace(',', ' ')
                     .replace('_', ' ')
                     .lower()
                     .split()) # <- Returns a list.

    words = [word.strip(IGNORE) for word in cleaned] # <- Reprocesses cleaned, dropping unwanted characters.

    return {word : words.count(word) for word in words}

### Alternatively, lines 4 and 9 can be combined. ###

def count_words(phrase):
    cleaned = [word.strip(IGNORE) for word in
               phrase.replace(',', ' ')
                     .replace('_', ' ')
                     .lower()
                     .split() # <- This creates a list by splitting on whitespace characters.
                     if word]

    return {word : cleaned.count(word) for word in cleaned}
```

This approach replaces the `for` loop in the previous approach with a [list comprehension][list-comprehension].
Note that the comprehension actually contains a `list` (_the result of calling `.split()`_) that it iterates through, stripping unwanted characters using `word.strip(IGNORE)`

The [dictionary comprehension][dict-comprehension] then processes the words list, calling [`.count(word)`][str-count] for each word (key) in the words list.


~~~~exercism/note
A [generator expression][generator-expression] cannot be used in this scenario due to the use of `count()` in the dictionary comprehension.
Generator expressions are not index-able, and can only be iterated through once.

[generator-expression]: https://dbader.org/blog/python-generator-expressions
~~~~


[dict-comprehension]: https://www.learnbyexample.org/python-dictionary-comprehension/
[list-comprehension]: https://treyhunner.com/2015/12/python-list-comprehensions-now-in-color/
[str-count]: https://docs.python.org/3/builtins/stdtypes.html#str.count
