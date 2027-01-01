# Introduction

A [`list`][list] is a mutable collection of items in _sequence_.
You have already used lists to store and access items.
Python's [list methods][list-methods] provide additional ways to add, remove, find, and rearrange those items.

Python's built-in collections follow a [design convention][mutating-methods]: methods that only modify a collection in place return `None` rather than the modified collection.
For example, `<list>.sort()` changes the order of the original list and returns `None`.
`append()` also adds an item and returns `None`, while `pop()` breaks the rule by removing an item and returning it.
Methods such as `count()` and `index()` return information about the list.

If you need to preserve the original list, you can make a [shallow copy][list-copy] with `<list>.copy()` before changing it.
The copy is a separate list, but the items it contains are still shared with the original.
Using the built-in [`sorted()`][sorted] function also leaves the original list unchanged and returns a new, sorted list.

[list]: https://docs.python.org/3/library/stdtypes.html#list
[list-copy]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[list-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[mutating-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[sorted]: https://docs.python.org/3/library/functions.html#sorted
