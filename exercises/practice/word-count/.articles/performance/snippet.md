| **String Length >>>**               | Length: 11 | Length: 2460 |
|:------------------------------------|:----------:|:------------:|
| `filter()` with `Counter()`         |  9.35e-07  |   4.88e-05   |
| `str.translate()` with `Counter()`  |  2.05e-06  |   5.11e-05   |
| `str.replace()` with `dict.get()`   |  4.73e-07  |   5.30e-05   |
| `str.replace()` and `defaultdict()` |  7.60e-07  |   5.90e-05   |
| String iteration with `dict.get()`  |  8.89e-07  |   1.63e-04   |
| `re.sub()` and `re.split()`         |  3.03e-06  |   3.68e-04   |
