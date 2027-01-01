# About

A [tuple][tuple] is an _immutable_ collection of items in _sequence_.

Like most collections (_see the built-ins [`list`][list], [`dict`][dict] and [`set`][set]_), `tuples` can hold any (or multiple) data type(s) — including other `tuples`.
The elements of a tuple can be iterated over using the `for item in <tuple>` construct.
If both element index and value are needed, `for index, item in enumerate(<tuple>)` can be used.

Like any [sequence][sequence], elements within `tuples` can be accessed via _bracket notation_ using a `0-based index` number from the left or a `-1-based index` number from the right.
Tuples support all [common sequence operations][common sequence operations], including selecting elements with _slice notation_.
Being _immutable_, `tuples` **do not** support [mutable sequence operations][mutable sequence operations].

In CPython, `tuples` typically use less memory than lists containing the same elements and have constant (_O(1)_) access time when using an index.
Their elements cannot be added, removed, replaced, or reordered in place, so tuples are less flexible when frequent changes or updates are needed.
If frequent updates or expansions are required, a `list`, `collections.deque`, or `array.array` might be a better data structure choice.

## Tuple Construction

Tuples can be formed in multiple ways, using either the `tuple` class constructor or the `(<element_1>, <element_2>)` (_`tuple` literal_) declaration.

### The `tuple()` Constructor

```python
>>> no_elements = tuple()
>>> no_elements
()

# The constructor *requires* an iterable, so single elements must be passed in a list or another tuple.
>>> one_element = tuple([16])
>>> one_element
(16,)
```

Strings are iterable, so using a single `str` as an argument to the `tuple()` constructor can have surprising results:

```python
# String elements (characters) are iterated through and added to the tuple
>>> multiple_elements_string = tuple("Timbuktu")
>>> multiple_elements_string
('T', 'i', 'm', 'b', 'u', 'k', 't', 'u')
```

Other iterables also have their elements added one by one.
For sets, the iteration order is not guaranteed.
A list preserves its element order when converted:

```python
>>> multiple_elements_list = tuple(["Parrot", "Bird", 334782])
>>> multiple_elements_list
('Parrot', 'Bird', 334782)

```

The iteration default for `dict` is over the **keys**.
To include both keys and values in a tuple made from a dictionary, use `<dict>.items()`,
which returns a view that can be iterated over as (`key`, `value`) tuples.

```python
>>> source_data = {"fish": "gold", "monkey": "brown"}

>>> multiple_elements_dict_1 = tuple(source_data)
>>> multiple_elements_dict_1
('fish', 'monkey')

>>> multiple_elements_dict_2 = tuple(source_data.items())
>>> multiple_elements_dict_2
(('fish', 'gold'), ('monkey', 'brown'))
```

### Tuple Literals

A tuple literal is a convenient way to group values without converting another iterable.
The _commas_ make a nonempty tuple literal, not the parentheses.
Parentheses usually make the grouping clearer.
An empty tuple is written `()`, and a one-item tuple needs a trailing comma.

```python
>>> no_elements = ()
>>> no_elements
()

>>> one_element = ("Guava",)
>>> one_element
('Guava',)
```

Parentheses are required for an empty tuple and needed in places to avoid ambiguity — such as passing a tuple as one argument to a function.
A one-item tuple can be written as `item,` or `(item,)`.

```python
>>> without_parentheses = "Parrot", "Bird", 334782

>>> without_parentheses
('Parrot', 'Bird', 334782)

>>> with_parentheses = ("Triangle", 60, 60, 60)

>>> with_parentheses
('Triangle', 60, 60, 60)
```

Other data structures can be included as `tuple` elements, including other `tuples`.

For a more readable display of nested tuples, use [`pprint()`][pprint].

```python
>>> from pprint import pprint

>>> nested_data_structures = (
...     {"fish": "gold", "monkey": "brown", "parrot": "grey"},
...     ("fish", "mammal", "bird"),
... )

>>> pprint(nested_data_structures, width=60)
({'fish': 'gold', 'monkey': 'brown', 'parrot': 'grey'},
 ('fish', 'mammal', 'bird'))

>>> nested_data_structures_1 = (
...     ["fish", "gold", "monkey", "brown", "parrot", "grey"],
...     ("fish", "mammal", "bird"),
... )

>>> pprint(nested_data_structures_1, width=60)
(['fish', 'gold', 'monkey', 'brown', 'parrot', 'grey'],
 ('fish', 'mammal', 'bird'))
```

Like `lists`, using the `+` operator with two tuples creates a new tuple containing the elements of both.

```python
>>> new_via_concatenate = ("George", 5) + ("cat", "Tabby")
>>> new_via_concatenate
('George', 5, 'cat', 'Tabby')

# The * operator repeats the elements of a tuple.
>>> first_group = ("cat", "dog", "elephant")

>>> multiplied_group = first_group * 3
>>> multiplied_group
('cat', 'dog', 'elephant', 'cat', 'dog', 'elephant', 'cat', 'dog', 'elephant')
```

## Accessing Data

Elements inside tuples (_like the other sequence types `str` and `list`_), can be accessed via _bracket notation_.
Indexes can be from **`left`** --> **`right`** (_starting at zero_) or **`right`** --> **`left`** (_starting at -1_).
A slice selects elements using `<tuple>[start:stop]`, just as it does for strings and lists.
Tuples have no `copy()` method.
Because a tuple is _immutable_, a full slice may return the original tuple rather than a separate object.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)

#name is at index 0 or index -4
>>> student_name = student_info[0]
>>> student_name
'Alyssa'

>>> student_name = student_info[-4]
>>> student_name
'Alyssa'

#age is at index 3 or index -1
>>> student_age_1 = student_info[3]
>>> student_age_1
8

>>> student_age_2 = student_info[-1]
>>> student_age_2
8
```

## Iteration Over Elements

Elements inside tuples can be _iterated over_ in a loop using `for item in <tuple>` syntax.
If both indexes and values are needed, `for index, item in enumerate(<tuple>)` can be used.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)
>>> for item in student_info:
...   print(item)
...
Alyssa
grade 3
female
8

>>> for index, item in enumerate(student_info):
...  print("Index is: " + str(index) + ", value is: " + str(item) + ".")
...
Index is: 0, value is: Alyssa.
Index is: 1, value is: grade 3.
Index is: 2, value is: female.
Index is: 3, value is: 8.
```

## Tuples as Records and Keys

Tuples are often used as _records_: related values grouped into a single unit of information, even when those values have different types.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)
```

A tuple's structure is fixed, but any mutable objects it contains can still be changed.

```python
>>> supplies = ("paint", ["red", "blue"])
>>> supplies[1].append("green")
>>> supplies
('paint', ['red', 'blue', 'green'])
```

To use a tuple as a dictionary key or a set member, **all its elements must be [hashable][hashability]**.
A tuple containing a list or dictionary cannot be used in either role because those contained objects are unhashable.
The enclosing tuple itself remains immutable.

```python
>>> cmyk_color_map = {
...         (.69, .3, .48, .1) : ("Teal 700", (59, 178, 146), 0x3BB292),
...         (0, .5, 1, 0) : ("Pantone 151", (247, 127, 1), 0xF77F01),
...         (.37, .89, 0, .44) : ("Pantone 267", (89, 16, 142), 0x59108E),
...         (0, 1, .46, .45) : ("Pantone 228", (140, 0, 76), 0x8C004C)
...     }

>>> unique_rgb_colors = {
...         (59, 178, 146),
...         (247, 127, 1),
...         (89, 16, 142),
...         (140, 0, 76),
...         (76, 0, 140)
...      }

>>> teal_700 = hash((59, 178, 146))

>>> teal_700 = hash(("Pantone 228", [(140, 0, 76), 0x8C004C]))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

## Extended Tuples and Related Data Types

Tuples are often used as _records_, but the data inside them can only be accessed via _position_/_index_.
The [`namedtuple()`][namedtuple] factory in the [`collections`][collections] module creates tuple subclasses whose elements can also be accessed by _name_.
Additionally, users can adapt a [`dataclass`][dataclass] to provide similar named attribute functionality, with some [pros and cons][dataclass pros and cons].

[collections]: https://docs.python.org/3/library/collections.html#module-collections
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[dataclass]: https://docs.python.org/3/library/dataclasses.html
[dataclass pros and cons]: https://stackoverflow.com/questions/51671699/data-classes-vs-typing-namedtuple-primary-use-cases
[dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[hashability]: https://docs.python.org/3/glossary.html#term-hashable
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[namedtuple]: https://docs.python.org/3/library/collections.html#collections.namedtuple
[pprint]: https://docs.python.org/3/library/pprint.html#pprint.pprint
[sequence]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
