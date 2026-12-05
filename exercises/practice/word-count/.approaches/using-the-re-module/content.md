# Using the `re` Module

```python
import re
from collections import Counter
from string import punctuation

def count_words(phrase):
    conditions = re.compile(r"[^_\s,:]+")
    return Counter(match.group().strip(punctuation) for match in
                   re.finditer(conditions, phrase.lower()))

### OR ###

import re
from collections import Counter

def count_words(phrase):
    conditions = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
    return Counter(conditions.findall(phrase.lower()))

### OR ###

import re
from collections import Counter

def count_words(sentence):
    conditions = re.compile(r"[\s_,\"]+")
    words = (re.sub(r'\A\W+', '', re.sub(r'\W+\Z', '', word))
             for word in conditions.split(sentence.lower()) if word)

    return Counter(words)
```

There are many variations of the regular expression approach that use several different regexes, in combination with several different [`re` module][re-module] methods.

The first variation uses [`re.finditer()`][re-finditer] to return a lazy iterator that is then fed to [`collections.Counter`][collections-counter].

The second variation uses [`re.findall()`][re-findall] to return a `list` that is fed to `collections.Counter`.

The final variation uses [`re.sub()`][re-sub] and [`re.split()`][re-split] to return a generator that is fed to `collections.Counter`.

Although these solutions may be shorter than some of the other approaches, importing the `re` module causes a large amount of overhead, and the regex functions are often slower than other solutions (especially `re.sub()`).
For more detail, take a look at the [performance article][article-performance].


[article-performance]: https://exercism.org/tracks/python/exercises/word-count/articles/performance
[collections-counter]: https://docs.python.org/3/library/collections.html#collections.Counter
[re-findall]: https://docs.python.org/3/library/re.html#re.findall
[re-finditer]: https://docs.python.org/3/library/re.html#re.finditer
[re-module]: https://docs.python.org/3/library/re.html
[re-split]: https://docs.python.org/3/library/re.html#re.split
[re-sub]: https://docs.python.org/3/library/re.html#re.sub
