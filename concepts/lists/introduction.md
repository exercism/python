# Introduction

A [list][list] is a mutable collection of items in _sequence_.
 They are an extremely flexible and useful data structure that many `built-in` methods and operations in Python produce as output.
Lists are _containers_: they hold references to other objects.
A `list` can contain objects of different types, including other collections such as lists, [tuples][tuples], [dictionaries][dicts], and [sets][sets].
 Content can be iterated over using the `for item in <list>` construct.
 If indexes are needed with the content, `for index, item in enumerate(<list>)` can be used.
 Elements within a `list` can be accessed via `0-based index` number from the left, or `-1-based index` number from the right.
 Lists can be copied in whole or in part using  _slice notation_ or `<list>.copy()`.

[dicts]: https://github.com/exercism/python/tree/main/concepts/dicts
[list]: https://docs.python.org/3/library/stdtypes.html#list
[sets]: https://github.com/exercism/python/tree/main/concepts/sets
[tuples]: https://github.com/exercism/python/tree/main/concepts/tuples
