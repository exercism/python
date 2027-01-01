# Introduction

A [`list`][list] is a mutable collection of items in _sequence_.
Lists are _containers_: they hold references to other objects.
A list can contain objects of different types, including other collections such as [tuples][tuple], [dictionaries][dict], [sets][set], and `lists`.
Like any [sequence][sequence type], items can be accessed via `0-based index` number from the left and `-1-based index` from the right.
Lists can be copied in whole or in part via [slice notation][slice notation] or `<list>.copy()`.

## Construction

A list literal uses square brackets, with commas between its elements.
An empty list is written `[]`, and a one-item list does not need a trailing comma.

```python
>>> empty = []
>>> one_item = ["Guava"]
>>> several_items = ["Parrot", "Bird", 334782]
>>> nested_items = [["Rose", "Lily"], ["Fern"]]
```

## Accessing Elements

As with strings, you can use brackets and an index to retrieve an element.
Indexes start at `0` from the left or `-1` from the right.

```python
>>> breakfast_foods = ["Oatmeal", "Fruit Salad", "Eggs", "Toast"]
>>> breakfast_foods[0]
'Oatmeal'

>>> breakfast_foods[2]
'Eggs'

>>> breakfast_foods[-1]
'Toast'
```

## Slicing

A [slice][slice notation] selects part of a list using `<list>[start:stop]`.
It includes the `start` index and excludes the `stop` index, returning a new list containing the selected elements.
The original list is left unchanged.

```python
>>> colors = ["Red", "Purple", "Green", "Yellow", "Orange", "Pink"]
>>> colors[1:4]
['Purple', 'Green', 'Yellow']
```

An optional `step` selects every second, third, or later element: `<list>[start:stop:step]`.
The default step is `1`.
With a positive step, omitting `start` begins at index `0`, and omitting `stop` continues to the end of the list.

```python
>>> colors = ["Red", "Purple", "Green", "Yellow", "Orange", "Pink"]
>>> colors[::2]
['Red', 'Green', 'Orange']

>>> colors[1::2]
['Purple', 'Yellow', 'Pink']
```

You may have seen `[::-1]` used to reverse a string.
It also returns a reversed copy of a list.

## Tools for Working With Lists

The built-in [`len()`][len] function returns the number of elements, while [`sum()`][sum] adds numeric elements together.

```python
>>> numbers = [2, 4, 6]
>>> len(numbers)
3

>>> sum(numbers)
12
```

Just like with strings, the `+` operator concatenates two lists into one new list.
And you can use [`in` or `not in`][membership] to check whether a list contains a value.

```python
>>> fruits = ["Guava", "Mango"] + ["Papaya"]
>>> fruits
['Guava', 'Mango', 'Papaya']

>>> "Mango" in fruits
True
```

_Unlike_ strings, lists are mutable: assigning to an index will replace the element in the original list.

```python
>>> fruits = ["Guava", "Mango", "Papaya"]
>>> fruits[-1] = "Pineapple"
>>> fruits
['Guava', 'Mango', 'Pineapple']
```

[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[len]: https://docs.python.org/3/library/functions.html#len
[list]: https://docs.python.org/3/library/stdtypes.html#list
[membership]: https://docs.python.org/3/reference/expressions.html#membership-test-operations
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[sum]: https://docs.python.org/3/library/functions.html#sum
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
