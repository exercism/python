# String Replace with Collections

```python
from string import punctuation
from collections import Counter

def count_words(phrase):
    words = (word.strip(punctuation)
             for word in phrase
             .replace(',', ' ')
             .replace('_', ' ')
             .lower().split()
             if word)

    return Counter(words)
```

This approach uses a [generator expression][generator-expression] to lowercase, clean, strip, and split the input phrase into words.

Words is then consumed by the [`Counter()`][collections-counter] from the [collections module][collections-module], which counts up the words.

For convenience, [`string.punctuation`][string-punctuation] is imported to replace ``'!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'``.

## Variation 1

Alternatively, [`collections.defaultdict()`][collections-defaultdict] can be used, but requires that the words generator be iterated through in an explicit loop:

```python
from string import punctuation
from collections import defaultdict

def count_words(phrase):
    words = (word.strip(punctuation)
             for word in phrase
             .replace(',', ' ')
             .replace('_', ' ')
             .lower().split()
             if word)

    counts = defaultdict(int)

    for word in words:
        counts[word] += 1

    return counts
```


[collections-counter]: https://docs.python.org/3/library/collections.html#collections.Counter
[collections-defaultdict]: https://docs.python.org/3/library/collections.html#collections.defaultdict
[collections-module]: https://docs.python.org/3/library/collections.html
[generator-expression]: https://dbader.org/blog/python-generator-expressions
[string-punctuation]: https://docs.python.org/3/library/string.html#string.punctuation
