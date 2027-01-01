# Introduction

In Python, a [tuple][tuple] is an _immutable_ collection of items in _sequence_.
Like `lists`, tuples can contain items of different types, including other collections.
Like strings, tuples do not let you add, remove, or replace their elements.
A tuple's structure is fixed, but any underlying mutable objects it contains can still change.

Tuples support the [common sequence operations][common sequence operations] you have used with `strings` and `lists`, including indexing, slicing, iteration, and membership checks.
Being _immutable_, `tuples` **do not** support [mutable sequence operations][mutable sequence operations].

Tuples are useful for grouping related values into a record, such as a name, a collection of interests, and an age.
You can retrieve each value by its position, or build a new tuple from existing values.

## Tuple Construction

The commas — not the parentheses — make a nonempty tuple literal.
Parentheses are usually included for readability, or when needed to make the grouping unambiguous.
An empty tuple is written `()`, and a one-item tuple needs a trailing comma.
Without the comma, parentheses simply group an expression.

```python
>>> empty = ()
>>> one_item = ("Mango",)
>>> one_item
('Mango',)

>>> just_a_string = ("Mango")
>>> just_a_string
'Mango'
```

The `tuple()` constructor builds a tuple from the elements of another iterable, such as a list or string.
For a string, each code point becomes a separate element.

```python
>>> tuple(["Mango", "Guava", "Papaya"])
('Mango', 'Guava', 'Papaya')

>>> tuple("AB")
('A', 'B')
```

## Accessing Tuple Elements

As with strings and lists, indexes start at `0` from the left or `-1` from the right.
If an element is itself a collection, a second index accesses an element inside that collection.

```python
>>> student = ("Alyssa", ("painting", "swimming"), 8)
>>> student[0]
'Alyssa'

>>> student[-1]
8

>>> student[1][0]
'painting'
```

You can also check membership with `in`, just as you do with a list.

## Combining Tuples

The `+` operator creates a new tuple containing the elements of both operands in order.
The original tuples remain unchanged.

```python
>>> name = ("Alyssa",)
>>> details = (("painting", "swimming"), 8)
>>> name + details
('Alyssa', ('painting', 'swimming'), 8)
```

## Iterating Over Tuple Records

A `for` loop visits each element of a tuple in order, just as it does with a list.
When the elements are themselves tuples, each iteration retrieves one inner tuple.

```python
>>> students = (("Alyssa", 8), ("Ravi", 9))
>>> for student in students:
...     print(student[0])
...
Alyssa
Ravi
```

If you need both the index and the element, [`enumerate(<tuple>)`][enumerate] behaves just as it does with lists.

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
