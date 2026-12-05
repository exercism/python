# String Translate with Counter

```python
from collections import Counter

def count_words(phrase):
    cleaner = phrase.maketrans({key: ' ' for key in ".,:-_!@$%^&"})
    cleaned = phrase.translate(cleaner).lower().split()
    results = Counter(stripped for word in cleaned
              if (stripped := word.strip("\"'")))
    
    return results
```

This approach (somewhat unusually) uses [`str.translate()`][str-translate] to filter out unwanted characters.

[`collections.Counter`][collections-counter] is then used to count the words.

The [generator expression][generator-expression] uses [`:=`, the assignment operator][assignment-expression] (_otherwise known as the "walrus" operator_), to ensure that empty strings are excluded from the count.


[assignment-expression]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[collections-counter]: https://docs.python.org/3/library/collections.html#collections.Counter
[generator-expression]: https://dbader.org/blog/python-generator-expressions
[str-translate]: https://docs.python.org/3/builtins/stdtypes.html#str.translate
