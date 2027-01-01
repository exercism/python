# About

A [`list`][list] is a mutable collection of items in _sequence_.
 Like most collections (_see the built-ins [`tuple`][tuple], [`dict`][dict] and [`set`][set]_), lists can hold references to any (or multiple) data type(s) - including other lists.
 They're considered a [sequence][sequence type] in Python, and can be copied in whole or in part via [slice notation][slice notation].
Like any sequence, elements within `lists` can be referenced by `0-based index` number from the left, or `-1-based index` number from the right.

Python provides many useful [methods][list-methods] for working with lists.

Some list methods alter the original list, while others return information without changing it.
Python's built-in collections follow a [design convention][mutating-methods]: methods that only modify a collection in place return `None`.
For example, `<list>.sort()` changes the order of the original list and returns `None`.
`append()` also adds an item and returns `None`, while `pop()` breaks the rule by removing an item and returning it.

If mutation is undesirable, make a shallow copy using a slice or `<list>.copy()` before calling a method that changes the list.

## Adding Items

Adding items to the end of an existing list can be done via `<list>.append(<item>)`:

```python
>>> numbers = [1, 2, 3]
>>> numbers.append(9)

>>> numbers
[1, 2, 3, 9]
```

Rather than _appending_, `<list>.insert(<index>, <item>)` adds the item to a _specific index_ within the list.
`<index>` is the index of the item _before which_ you want the new item to appear.
`<item>` is the element to be inserted.

**Note**: If `<index>` is 0, the item will be added to the start of the list.
If `<index>` is greater than the final index on the list, the item will be added in the final position -- the equivalent of using `<list>.append(<item>)`.

```python
>>> numbers = [1, 2, 3]
>>> numbers.insert(0, -2)

>>> numbers
[-2, 1, 2, 3]

>>> numbers.insert(1, 0)

>>> numbers
[-2, 0, 1, 2, 3]
```

An `iterable` can be _combined_ with an existing list (concatenating the two) via `<list>.extend(<iterable>)`.
`<list>.extend(<iterable>)` will _unpack_ the supplied iterable, adding its elements in the same order to the end of the target list.
Using `<list>.append(<item>)` in this circumstance would add the entire iterable as a _**single item**_.

```python
>>> numbers = [1, 2, 3]
>>> other_numbers = [5, 6, 7]

>>> numbers.extend(other_numbers)

>>> numbers
[1, 2, 3, 5, 6, 7]

>>> numbers.extend([8, 9])

>>> numbers
[1, 2, 3, 5, 6, 7, 8, 9]
```

## Removing Items

`<list>.remove(<item>)` can be used to remove an element from the list.
 `<list>.remove(<item>)` will throw a `ValueError` if the element is not present in the list.

```python
>>> numbers = [1, 2, 3]
>>> numbers.remove(2)

>>> numbers
[1, 3]

# Trying to remove a value that is not in the list throws a ValueError.
>>> numbers.remove(0)
Traceback (most recent call last):
  ...
ValueError: list.remove(x): x not in list
```

Alternatively, using `<list>.pop(<index>)` method will both remove **and** `return` an element for use.

`<list>.pop(<index>)` takes one optional parameter: the `index` of the element to remove and return.
If the optional `<index>` argument is not specified, the last element of the list will be removed and returned.
If the specified index is outside the list, an `IndexError` is raised.

```python
>>> numbers = [1, 2, 3]
>>> numbers.pop(0)
1

>>> numbers
[2, 3]
>>> numbers.pop()
3

>>> numbers
[2]

# This will throw an error because there is only index 0.
>>> numbers.pop(1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: pop index out of range
```

All items can be removed from a `list` via `<list>.clear()`.
It does not take any parameters.

```python
>>> numbers = [1, 2, 3]
>>> numbers.clear()

>>> numbers
[]
```

## Reversing and reordering

`<list>.reverse()` reverses the original list _in place_ and returns `None`.
To preserve the original list, use `<list>[::-1]` to create a reversed copy, or [`reversed(<list>)`][reversed] to get an [iterator][iterator] over its elements in reverse order.

```python
>>> numbers = [1, 2, 3]
>>> numbers.reverse()

>>> numbers
[3, 2, 1]
```

A list can be re-ordered _**in place**_ with the help of [`<list>.sort()`][sort].
Default sort order is _ascending_ from the left.
The Python docs offer [additional tips and techniques for sorting][sorting how to].

~~~~exercism/note
[Timsort][timsort] was created for Python in 2002 by [Tim Peters (1952–2026)][tim-peters], whose contributions helped shape both the language and its community.
Since Python 3.11, CPython has used [Powersort's merge strategy within Timsort][powersort-history], building on Tim's work.
You can read more details and discussion on the change from the core Python team in GitHub [issue 78742][78742].

For technical details on [Powersort][powersort], see the J. Ian Munro and Sebastian Wild paper [Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs][nearly-optimal-mergesorts].

[78742]: https://github.com/python/cpython/issues/78742
[nearly-optimal-mergesorts]: https://arxiv.org/abs/1805.04154
[powersort]: https://www.wild-inter.net/publications/munro-wild-2018
[powersort-history]: https://power-sort.github.io/
[tim-peters]: https://discuss.python.org/t/in-memoriam-tim-peters-1952-2026/110028
[timsort]: https://en.wikipedia.org/wiki/Timsort
~~~~

```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]

# The default sort order is *ascending*.
>>> names.sort()

>>> names
['Bruce', 'Natasha', 'Thor', 'Tony']
```

To sort a list in _descending_ order, pass a `reverse=True` argument to the method:

```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]
>>> names.sort(reverse=True)

>>> names
['Tony', 'Thor', 'Natasha', 'Bruce']
```

For cases where mutating the original `list` is undesirable, the built-in functions [`sorted()`][sorted] and [`reversed()`][reversed] can be used.
 `sorted(<list>)` will return a sorted _copy_, and takes the same parameters as `<list>.sort()`.
 `reversed(<list>)` returns an _iterator_ that yields the list's items in reverse order.
 `Iterators` will be covered in detail in another exercise.

## Occurrences of an item in a list

Finding the number of occurrences of an element in a list can be done with the help of `<list>.count(<item>)`.
 It returns the total number of times `<item>` appears as an element in the list.

```python
>>> items = [1, 4, 7, 8, 2, 9, 2, 1, 1, 0, 4, 3]

>>> items.count(1)
3
```

## Finding the index of items

`<list>.index(<item>)` will return the index number of the _first occurrence_ of an item passed in.
 If there are no occurrences, a `ValueError` is raised.
The returned index is zero-based and measured from the start of the list.

```python
>>> items = [7, 4, 1, 0, 2, 5]
>>> items.index(4)
1

>>> items.index(10)
Traceback (most recent call last):
  ...
ValueError: list.index(x): x not in list
```

Optional `start` and `stop` indexes narrow the search to a section of the list.
The returned index is still measured from the start of the whole list:

```python
>>> names = ["Tina", "Leo", "Thomas", "Tina", "Emily", "Justin"]
>>> names.index("Tina")
0

>>> names.index("Tina", 2, 5)
3
```

If the exact position of an element is not needed, the built-in `in` operator is more efficient for verifying membership.

```python
>>> names = ["Tina", "Leo", "Thomas", "Tina", "Emily", "Justin"]

>>> "Thomas" in names
True
```

## Making Copies

Assigning a list to another name does not copy it: both names refer to the same list.
To make changes independently, first create a shallow copy with `<list>.copy()`.

The copy is a separate outer list, but its contained objects are still shared with the original.
Adding or removing elements in the copy leaves the original list unchanged.
Changing a shared inner list or dictionary affects **both**.
If you also need independent copies of those nested objects, consider [`copy.deepcopy()`][deepcopy] instead.

For a detailed explanation of names, values, list, and nested list behavior, take a look at this excellent blog post from [Ned Batchelder][ned batchelder] -- [Names and values: making a game board][names and values].
 [Shallow vs Deep Copying of Python Objects][shallow vs deep] also offers a good rundown of copy considerations.

[deepcopy]: https://docs.python.org/3/library/copy.html
[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[iterator]: https://docs.python.org/3/glossary.html#term-iterator
[list-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutating-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[names and values]: https://nedbatchelder.com/blog/201308/names_and_values_making_a_game_board.html
[ned batchelder]: https://nedbatchelder.com/
[reversed]: https://docs.python.org/3/library/functions.html#reversed
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[shallow vs deep]: https://realpython.com/copying-python-objects/
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[sort]: https://docs.python.org/3/library/stdtypes.html#list.sort
[sorted]: https://docs.python.org/3/library/functions.html#sorted
[sorting how to]: https://docs.python.org/3/howto/sorting.html
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
