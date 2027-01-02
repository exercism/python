# Sequences

A sequence is an ordered, indexable collection of items.
"Ordered" means that each item occupies a specific position in the `sequence` — it does not mean "sorted".
Python's `list`, `tuple`, `str`, `bytes`, `bytearray`, and `range` types belong to this wider family.
They share a common interface that includes indexing, slicing, membership checks, and iteration.
A function that relies on these shared operations can accept several sequence types without separate implementations or type checks for each.

Sequences can be mutable or immutable.
Lists and `bytearray` objects are mutable, supporting changes such as [slice assignment][slice-assignment], `.append()`, `.extend()`, and `.reverse()`.
Tuples, strings, `bytes`, and ranges are _immutable_ — their elements cannot be replaced, added, or removed in place.

## Familiar Operations Across Sequence Types

The built-in sequence types above support these [common operations][common-sequence-operations]:

| Operation | Purpose |
| --- | --- |
| `value in sequence` / `value not in sequence` | Check whether a value is present or absent. |
| `len(sequence)` | Get the number of items. |
| `sequence.index(value)` | Find the index of the first matching item, raising `ValueError` if there is no match. |
| `sequence.count(value)` | Count matching items. |
| `for item in sequence` | Visit items in sequence order. |
| `for index, item in enumerate(sequence)` | Visit items together with their indexes. |
| `min(sequence)` / `max(sequence)` | Find the smallest or largest item, provided elements can be compared. |

For a list or tuple containing other collections, membership checks compare top-level items rather than searching recursively.
Similarly, `len()` counts top-level items, not the contents of nested collections.
Strings also support substring membership checks, such as `"tram" in "tramway"`.

Without a `default` argument, `min()` and `max()` raise `ValueError` for an empty sequence.
Comparing incompatible items, such as integers and strings, raises `TypeError`.

## One Function, Several Sequence Types

When writing a function, think about which operations it needs to perform on its inputs.
If it needs to select part of a sequence, it can use slicing across several types.
We can write the operation once and use it with different representations of our data.

The shared behavior must have a useful meaning for the task, but the function does not need every detail of each type.

Suppose we want the intermediate stops on a tram route, leaving out its starting station and destination.
We can use a slice to select them:

[comment]: # (python-check: run)

```python
def middle_items(sequence):
    return sequence[1:-1]
```

The slice starts at index `1`, leaving out the first item, and stops before index `-1`, leaving out the last item.
With a list of stop names, the function returns a list of intermediate stops:

```python
>>> middle_items(["Depot", "Museum", "Market", "Harbor"])
['Museum', 'Market']
```

If the same route is stored as a `tuple`, we can use the function without changing it:

```python
>>> middle_items(("Depot", "Museum", "Market", "Harbor"))
('Museum', 'Market')
```

A display might use single-letter station codes instead of full names.
A string of codes will work as well:

```python
>>> middle_items("DMRH")
'MR'
```

Those codes can also be represented as `bytes`.
The `b` prefix below marks a bytes literal:

```python
>>> middle_items(b"DMRH")
b'MR'
```

These four types provide a common interface for slicing: the same slice notation selects a subsequence from each.
In these examples, the result also retains the input’s type.

## Indexing and Slicing

You have already used indexing and slicing with strings, lists, and tuples.
These operations follow the same positional rules across the sequence types we've introduced.

### Selecting an Element

An index identifies an item's position, starting at `0` for the first element.
Negative indexes count from the end, starting at `-1` for the last item:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[0]
'Depot'
>>> route[1]
'Museum'
>>> route[-1]
'Harbor'
```

Indexing returns the _element itself_, whatever its type.
A list or tuple can contain different types of elements, including other collections.
If the selected element is another collection, indexing returns that collection — not its contents.
Slicing instead returns a subsequence containing the selected elements:

```python
>>> nested_route = ["Depot", ("Museum", "Market"), "Harbor"]
>>> nested_route[1]
('Museum', 'Market')
>>> nested_route[1:2]
[('Museum', 'Market')]
```

Indexing a string returns a string containing one code point.
Keep this in mind when attempting to slice a Unicode string that may have combining characters.

For `bytes`, each item is an integer from `0` to `255`.
In our ASCII station codes, the byte value for `M` is `77`:

```python
>>> codes = b"DMRH"
>>> codes[1]
77
>>> codes[1:2]
b'M'
```

The index returns one integer item — slicing returns a `bytes` sequence containing that item.

### Selecting a Subsequence

A slice selects items between boundaries, written as `sequence[start:stop]`.
The start is included — the stop is excluded:

```python
>>> route[1:3]
['Museum', 'Market']
>>> route[1:2]
['Museum']
```

Even when the slice contains only one item, the result is still a sequence.
The same applies to a tuple:

```python
>>> tuple_route = ("Depot", "Museum", "Market", "Harbor")
>>> tuple_route[1:2]
('Museum',)
```

For a left-to-right slice, omitting the start selects from index `0` and omitting the stop selects through the end.
Negative boundaries count from the end, exactly as negative indexes do:

```python
>>> route[:2]
['Depot', 'Museum']
>>> route[2:]
['Market', 'Harbor']
>>> route[1:-1]
['Museum', 'Market']
```

### Boundaries and Empty Results

An index must identify an **_existing item_** — for this four-stop route, `route[4]` raises `IndexError`.
Slice boundaries can extend beyond the sequence, but select only the items available:

```python
>>> route[:10]
['Depot', 'Museum', 'Market', 'Harbor']
>>> route[3:10]
['Harbor']
```

A slice that selects no items returns an empty sequence of the corresponding built-in type:

```python
>>> route[4:]
[]
>>> tuple_route[2:2]
()
>>> "DMRH"[3:1]
''
```

The string slice uses the default forward direction, so a start beyond the stop index selects no items.
A negative step can travel in the opposite direction.

## Slice Steps and Reversal

The full slice notation is `sequence[start:stop:step]`.
The step defaults to `1`, selecting consecutive items in the forward direction.
A step of `2` selects every other item:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[::2]
['Depot', 'Market']
```

In `[::2]`, both boundaries are omitted, so the slice considers the whole route, selecting indexes `0` and `2`.

### Walking Backward

A negative step visits positions from right-to-left.
`start` is still included and `stop` is still excluded, but the boundaries must suit the direction of travel:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[1:3]
['Museum', 'Market']
>>> route[2:0:-1]
['Market', 'Museum']
```

This backward slice starts at the index of "Market" (`2`), visits "Museum" at index `1`, and stops before "Depot" at index `0`.
Changing only the step does not reverse the forward slice:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[1:3:-1]
[]
```

Starting at index `1` and moving backward cannot reach the stop boundary at index `3`, so this slice selects no items.

Negative indexes can also specify the boundaries:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[-2:-4:-1]
['Market', 'Museum']
```

Here, `-2` identifies "Market" and `-4` identifies "Depot".
Negative indexes count positions from the end — a negative step controls the direction of travel.
They are separate choices.

### Reversing the Whole Sequence

When we omit both boundaries with a step of `-1`, slicing starts at the last item and continues through the first:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[::-1]
['Harbor', 'Market', 'Museum', 'Depot']
>>> "DMRH"[::-1]
'HRMD'
```

Omitted boundaries depend on the direction of the step.
In a backward slice, leaving out the stop allows the slice to include index `0`.
Writing `0` as the stop would exclude that item:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[:0:-1]
['Harbor', 'Market', 'Museum']
```

Likewise, an omitted stop is not the same as an explicit `-1`, which identifies the last item.
A step of zero is invalid and raises a `ValueError`.

## Changing a Slice or Building a Replacement Sequence

Slicing selects a subsequence without changing the original, whether the sequence is mutable or immutable.
To edit an immutable sequence, we build a replacement sequence and rebind the name — the original remains unchanged.
Changing a selected part **_in place_** requires a mutable sequence.

Suppose a tram route needs a detour.
Instead of stopping at "Museum" and "Market", the tram will stop at "Park".
We can describe this change using a list of stop names or a string of station codes, but changing the existing object and building a replacement are different operations.

### Slice Assignment Changes an Existing List

A list supports slice assignment, with the slice on the left of `=` and replacement items on the right:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> shared_route = route
>>> route[1:3] = ["Park"]
>>> route
['Depot', 'Park', 'Harbor']
>>> shared_route
['Depot', 'Park', 'Harbor']
```

Replacing the items at indexes `1` and `2` with one item leaves three stops instead of four.
For a slice with the default step of `1`, the replacement can contain fewer or more items, or be empty to remove the selected items.

The names `shared_route` and `route` refer to the same list — assigning another name does not copy it.
Slice assignment changes that list, so both names show the update.
If you need a separate list, make a copy before changing its elements.
For this list of strings, `route.copy()` or `route[:]` is sufficient.
However, a shallow copy will still share any nested objects.
For a visual explanation of shared references in nested lists, see Ned Batchelder's [Names and values: making a game board][names-and-values].
The [Python tutorial's list examples][list-slicing-tutorial] show further slice-assignment examples.

### String Reconstruction Creates a Replacement

A string is immutable, so we cannot assign to a slice of it.
For example, `codes[1:3] = "P"` raises a `TypeError`.
So the strategy here is to select the parts to keep, concatenate them with the new code, and assign the result back to `codes`:

```python
>>> codes = "DMRH"
>>> original_codes = codes
>>> codes = codes[:1] + "P" + codes[3:]
>>> codes
'DPH'
>>> original_codes
'DMRH'
```

This expression concatenates the prefix `"D"`, the replacement `"P"`, and the suffix `"H"` into a new string.
The assignment then rebinds the name `codes` to that new string.
The original string has not changed, so `original_codes` still refers to `"DMRH"`.

Both examples describe the same detour, but only the `list` example uses slice assignment.
The string example uses slicing, concatenation, and _reassignment_.
We can also build a replacement list this way — mutability permits changes in place but does not require them.

Tuples are immutable too.
To build a revised route using a tuple, concatenate tuple slices with a replacement:

```python
>>> route = ("Depot", "Museum", "Market", "Harbor")
>>> route = route[:1] + ("Park",) + route[3:]
>>> route
('Depot', 'Park', 'Harbor')
```

As with the string, this creates a replacement and rebinds `route` — it does not change the original tuple.

### Slice Assignment with a Step

When assigning to a slice whose step is not `1`, the replacement must contain **_exactly_** as many items as the slice selects.
This slice selects two stops and replaces them with two new stops:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> route[::2] = ["Station", "Park"]
>>> route
['Station', 'Museum', 'Park', 'Harbor']
```

Using just one replacement item for `route[::2]` would raise a `ValueError`.
Unlike the earlier contiguous replacement, this operation changes the selected items without changing the list's length.

## Iterating Over Sequences

You have already used `for` loops to walk through strings, lists, and tuples.
Sequence iteration visits elements in order, without requiring us to retrieve each element by index.
For our tram route, we can use this shared behavior to prepare numbered stop labels for a display.

### Visiting Elements with a Number

The built-in `enumerate()` pairs each element with a number as we iterate.
By default, numbering starts at `0`, matching the sequence's indexes.
For display labels, we can choose `start=1` instead:

[comment]: # (python-check: run)

```python
def stop_labels(route):
    labels = []
    for number, stop in enumerate(route, start=1):
        labels.append(f"{number}. {stop}")
    return labels
```

This function works with both lists and tuples of stop names:

```python
>>> stop_labels(["Depot", "Museum", "Market", "Harbor"])
['1. Depot', '2. Museum', '3. Market', '4. Harbor']
>>> stop_labels(("Depot", "Museum", "Market", "Harbor"))
['1. Depot', '2. Museum', '3. Market', '4. Harbor']
```

The same loop works with a string of station codes:

```python
>>> stop_labels("DMRH")
['1. D', '2. M', '3. R', '4. H']
```

The display numbers start at `1`, but the positions in the original sequence still start at index `0`.
The function always builds and returns a list of labels, regardless of the input's type.
Unlike our earlier slicing function, it chooses a result type explicitly.

As with indexing, iteration gives us the elements themselves.
A string supplies one-code-point strings, while `bytes` supply integers.
Nested collections are visited as elements rather than automatically flattened.

### Sequences Are Also Iterables

An object that can supply its elements for iteration is called an _iterable_.
All sequence types are iterable, but not every iterable is a sequence.
Being able to use an object in a `for` loop does not, by itself, promise indexing, slicing, or a length.

The `stop_labels()` function only needs iteration — it never asks for a particular index or slice.
That means it can also work with other iterables whose elements make suitable labels.
Later, generators and other iterator-based tools will let us use that approach when values arrive one at a time instead of being stored in a sequence.

## Bringing It Together

We can handle our tram detour across several sequence types by choosing a consistent contract: return a replacement sequence without changing the input.

[comment]: # (python-check: run)

```python
def replace_section(sequence, start, stop, replacement):
    return sequence[:start] + replacement + sequence[stop:]
```

The function selects the parts before and after the section being replaced, then concatenates them with the replacement.
For a list of stop names, we pass the new stops as a list:

```python
>>> route = ["Depot", "Museum", "Market", "Harbor"]
>>> replace_section(route, 1, 3, ["Park"])
['Depot', 'Park', 'Harbor']
>>> route
['Depot', 'Museum', 'Market', 'Harbor']
```

Although the input list is mutable, this function builds a replacement rather than changing it in place.
For a tuple route, supply a tuple.
For a string of station codes, supply a string:

```python
>>> replace_section(("Depot", "Museum", "Market", "Harbor"), 1, 3, ("Park",))
('Depot', 'Park', 'Harbor')
>>> replace_section("DMRH", 1, 3, "P")
'DPH'
```

The function needs slicing and concatenation with a compatible replacement, without separate implementations or type checks.
Not every sequence supports both operations — `range`, for example, supports slicing but not concatenation.

Each function relies on a particular interface: slicing for `middle_items()`, iteration for `stop_labels()`, and slicing plus compatible concatenation for `replace_section()`.
Different sequence types can provide that interface, allowing us to reuse the function without treating those types as interchangeable in every respect.

[common-sequence-operations]: https://docs.python.org/3/builtins/stdtypes.html#common-sequence-operations
[list-slicing-tutorial]: https://docs.python.org/3/tutorial/introduction.html#lists
[names-and-values]: https://nedbatchelder.com/blog/201308/names_and_values_making_a_game_board
[slice-assignment]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
