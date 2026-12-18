# `filter()` with `collections.Counter()`

```python
from collections import Counter
from string import punctuation

def count_words(sentence):
    words = filter(None, (
        word.strip(punctuation)
        for word in sentence
            .lower()
            .replace("_", " ")
            .replace(",", " ")
            .split()
    ))
    return Counter(words)
```

This approach begins by lowercasing the input sentence with [`str.lower()`][str-lower] and cleaning the input using [`str.replace()`][str-replace].
It then splits the sentence into words and iterates over them using [`str.split()`][str-split] and a [generator expression][generator-expression].

For each word in the sentence, any leftover punctuation is removed using [`str.strip()`][str-strip] and [`string.punctuation`][string-punctuation].
(Importing `punctuation` is only for convenience, a string containing ``!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~`` would work as well, as long as the input only contains ASCII characters.)

Since the punctuation removal may leave empty strings, the generator expression is fed into [`filter()`][builtin-filter] with `None` as the first argument, which makes `filter()` discard any items that evaluate to `False` (i.e., items that are "falsy").
An alternative would be to provide the [lambda][lambda] expression `lambda item: item` as the first argument instead of `None`, which would yield the same results.

Once the words are `filter`ed, a [`Counter`][collections-counter] from the [`collections` module][collections-module] is constructed from the resulting iterator. Since `Counter`s are a subclass of dictionaries, the `Counter` can then be directly returned as the result.

## Variation 1

Alternatively, an `if` clause could be used instead of `filter()`, and the result can be directly fed into `Counter()`:

```python
from collections import Counter
from string import punctuation

def count_words(sentence):
    return Counter(
        word.strip(punctuation)
        for word in sentence
            .lower()
            .replace("_", " ")
            .replace(",", " ")
            .split()
        if word.strip(punctuation)
    )
```

However, this has extra overhead from calling `strip()` twice and is debatably less readable.

## Variation 2

Alternatively, you could avoid the overhead by using [`:=`, the assignment operator][assignment-expression] (also known as the walrus operator):

```python
from collections import Counter
from string import punctuation

def count_words(sentence):
    return Counter(
        stripped
        for word in sentence
            .lower()
            .replace("_", " ")
            .replace(",", " ")
            .split()
        if (stripped := word.strip(punctuation))
    )
```


[assignment-expression]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[builtin-filter]: https://docs.python.org/3/builtins/functions.html#filter
[collections-counter]: https://docs.python.org/3/library/collections.html#collections.Counter
[collections-module]: https://docs.python.org/3/library/collections.html
[generator-expression]: https://dbader.org/blog/python-generator-expressions
[lambda]: https://docs.python.org/3/glossary.html#term-lambda
[string-punctuation]: https://docs.python.org/3/library/string.html#string.punctuation
[str-lower]: https://docs.python.org/3/builtins/stdtypes.html#str.lower
[str-replace]: https://docs.python.org/3/builtins/stdtypes.html#str.replace
[str-split]: https://docs.python.org/3/builtins/stdtypes.html#str.split
[str-strip]: https://docs.python.org/3/builtins/stdtypes.html#str.strip
