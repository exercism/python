# Performance

In this article, we will find out how to most efficiently count the number of words used in a given phrase.

The [introduction page][approaches-intro] lists many approaches to this exercise, and the detail pages list some additional variations of those approaches as well.
For our performance investigation, we will include the following solutions:

1. [String iteration and concatenation][approach-string-iteration-with-dict] with `dict.get()`.
1. [String iteration and slicing][approach-string-iteration-with-dict] with `dict.get()`.
1. [`str.replace()` with `dict.get()`][approach-str-replace-with-dict].
1. `str.replace()` with [comprehensions][approach-str-replace-with-comprehensions].
1. `str.replace()` and [`collections.Counter()`][approach-str-replace-with-collections].
1. `str.replace()` and [`collections.defaultdict()`][approach-str-replace-with-collections].
1. [`re.finditer()`][approach-using-the-re-module] with `collections.Counter()`.
1. [`re.findall()`][approach-using-the-re-module] with `collections.Counter()`.
1. [`re.sub()` and `re.split()`][approach-using-the-re-module] with `collections.Counter()`.
1. [`str.translate()`][approach-str-translate-with-counter] with `collections.Counter()`.
1. [`filter()`][approach-filter-with-counter] with `collections.Counter()`.


## Benchmarks

To benchmark these functions, we wrote a small [benchmarking script][benchmark-application] using the [timeit][timeit] module along with third-party libraries [numpy][numpy] and [pandas][pandas].

All idiomatic approaches are `O(n)`, meaning that the time taken scales linearly with the length of the input phrase.
However, the various approaches can have very different amounts of overhead due a variety of factors.

This is illustrated by the table of timings below:


| **String Length >>>**                                    |  Length: 11  |  Length: 36  |  Length: 119  |  Length: 490  |  Length: 2460  |
|:---------------------------------------------------------|:------------:|:------------:|:-------------:|:-------------:|:--------------:|
| `filter()` with `collections.Counter()`                  |   9.35e-07   |   1.44e-06   |   3.68e-06    |   1.07e-05    |    4.88e-05    |
| `str.replace()` and `collections.Counter()`              |   9.15e-07   |   1.48e-06   |   3.75e-06    |   1.12e-05    |    5.03e-05    |
| `str.translate()` with `collections.Counter()`           |   2.05e-06   |   2.98e-06   |   5.50e-06    |   1.34e-05    |    5.11e-05    |
| `str.replace()` with `dict.get()`                        |   4.73e-07   |   1.03e-06   |   3.49e-06    |   1.16e-05    |    5.30e-05    |
| `str.replace()` and `collections.defaultdict()`          |   7.60e-07   |   1.45e-06   |   4.62e-06    |   1.43e-05    |    5.90e-05    |
| `re.findall()` with `collections.Counter()`              |   8.91e-07   |   1.61e-06   |   4.43e-06    |   1.43e-05    |    6.92e-05    |
| `re.finditer()` with `collections.Counter()`             |   1.76e-06   |   2.87e-06   |   7.58e-06    |   2.43e-05    |    1.09e-04    |
| String iteration and slicing with `dict.get()`           |   9.60e-07   |   2.31e-06   |   7.74e-06    |   3.13e-05    |    1.60e-04    |
| String iteration and concatenation with `dict.get()`     |   8.89e-07   |   2.41e-06   |   7.96e-06    |   3.22e-05    |    1.63e-04    |
| `re.sub()` and `re.split()` with `collections.Counter()` |   3.03e-06   |   7.07e-06   |   2.79e-05    |   7.53e-05    |    3.68e-04    |
| `str.replace()` with comprehensions                      |   5.21e-07   |   1.48e-06   |   9.40e-06    |   6.90e-05    |    1.52e-03    |


Keep in mind that all these approaches are rather fast, and that benchmarking at this granularity can be unstable.
That caveat in mind, the `filter()` approach benchmarks fastest, and the "`str.replace()` with comprehensions" approach was the slowest.
The "`re.sub()` and `re.split()`" approach was the second slowest, being around 2-3 times as slow as the other two regex approaches.

Measurements were taken on an M3 Mac running MacOS Sequoia.
Tests used `timeit.Timer.autorange()`, repeated 3 times.
Time is reported in seconds taken per string after calculating the 'best of' time.
The [`timeit` module][timeit] docs have more details, and [note.nkmk.me][note-nkmk-me] has a nice summary of methods.


[approach-filter-with-counter]: https://exercism.org/tracks/python/exercises/word-count/approaches/filter-with-counter
[approach-str-replace-with-collections]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-replace-with-collections
[approach-str-replace-with-comprehensions]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-replace-with-comprehensions
[approach-str-replace-with-dict]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-replace-with-dict
[approach-str-translate-with-counter]: https://exercism.org/tracks/python/exercises/word-count/approaches/str-translate-with-counter
[approach-string-iteration-with-dict]: https://exercism.org/tracks/python/exercises/word-count/approaches/string-iteration-with-dict
[approach-using-the-re-module]: https://exercism.org/tracks/python/exercises/word-count/approaches/using-the-re-module
[approaches-intro]: https://exercism.org/tracks/python/exercises/word-count/approaches/introduction.md
[benchmark-application]: https://github.com/exercism/python/blob/main/exercises/practice/word-count/.articles/performance/code/Benchmark.py
[note-nkmk-me]: https://note.nkmk.me/en/python-timeit-measure/
[numpy]: https://numpy.org/
[pandas]: https://pandas.pydata.org/
[timeit]: https://docs.python.org/3/library/timeit.html#python-interface
