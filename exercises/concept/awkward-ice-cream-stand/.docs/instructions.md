# Instructions

The Awkward Ice-Cream Stand(tm) has an automated flavor generator with a bit more enthusiasm than judgment.
Its recent suggestions include `Brown Crunch`, `Mango Cats`, and `Silence Cherry` — but a promising name does not guarantee a flavor can be manufactured or will be affordable to produce.
The stand's programmers went wild with creativity, but scrimped on planning, supply-chain management, and marketing.
These shortcomings have made the ice-cream stand truly live up to its "Awkward" moniker.
Help the stand turn its suggestions into usable labels, check production plans, arrange supplies, and prepare customer orders.

Our unusual flavor names and setting are inspired by [Janelle Shane's AI Weirdness][ai-weirdness].

Consider each task below as independent, so a function does not need to call functions from earlier tasks.
We check the behavior described in each task rather than requiring walrus syntax.
However, we'd like you to get some good practice using [assignment expressions][assignment-expressions] to retain a value where it is checked and reused.

All supplied inputs satisfy the parameter formats below, so you don't need to add input validation or raise exceptions.

## 1. Prepare flavor labels

The flavor generator decorates its suggestions with inconsistent capitalization and punctuation.
It feels that this "variation" adds "ambiance".
The marketing department feels differently.
Implement `prepare_flavor_labels(suggestions)` to turn a [list][lists] of [strings][strings] into a new list of consistent display labels.

For each suggestion:

- From the beginning and end, remove any combination of these characters only: ordinary spaces, `~`, `-`, `.`, and `;`.
- Convert the remaining string using Python's [`str.title()`][str-title] behavior.
- Discard empty results and keep each cleaned label only once.

Preserve first-seen order after cleanup.
Avoid altering spaces or punctuation _inside_ a name, and leave the original list you are passed unchanged.
An empty input returns an empty list.

```python
>>> prepare_flavor_labels(["~~ BROWN CRUNCH...", "goat cookie;", "GOAT COOKIE", " ;~-."])
['Brown Crunch', 'Goat Cookie']
>>> prepare_flavor_labels(["lemon-oreo", "copper  custard"])
['Lemon-Oreo', 'Copper  Custard']
```

## 2. Check today's ingredient stock

Before planning production, the stand needs to know which flavors it can make without resupply.
It needs your help to fill in the missing inventory code.
Implement `check_ingredient_stock(recipes, available_ingredients)`.
The `recipes` argument is a list of recipe [dictionaries][dictionaries].
The second argument is a [set][sets] of ingredient names already on hand.

A recipe is a dictionary containing:

- `name`: a flavor name.
- `ingredients`: a dictionary of required ingredient names and their non-negative [integer][integers] cost for this recipe.
- `preparation_cost`: an additional non-negative integer cost.
- Optional `note`: descriptive context, ignored by these calculations.

For this task, recipe names are unique.
Check only whether each ingredient name is _present_ in the available stock.
We don't need to calculate pricing yet.
One twist: a zero-cost ingredient is still required.
You can use the same stock snapshot for every recipe in this task without deducting quantities or checking affordability.

Return a dictionary with two entries:

- `ready`: a list of flavor names that need no resupply, in recipe order.
- `missing`: a dictionary mapping each blocked flavor's name to a set of all its missing ingredient names.

```python
>>> recipes = [
...     {"name": "Mango Cats", "ingredients": {"mangoes": 2, "cats": 10}, "preparation_cost": 5},
...     {"name": "Silence Cherry", "ingredients": {"cherries": 2}, "preparation_cost": 9},
... ]
>>> check_ingredient_stock(recipes, {"mangoes", "cherries"})
{'ready': ['Silence Cherry'], 'missing': {'Mango Cats': {'cats'}}}
```

A recipe with no ingredients is ready because it requires no supplies.
An empty recipe list returns `{'ready': [], 'missing': {}}`.
Leave the supplied recipes and stock unchanged.

## 3. Prepare a tasting shortlist

Having ingredients is one constraint.
_Affording production_ is another.
The flavor generator’s enthusiasm and creativity stem from its utter disregard for practical matters like expense and procurement difficulty.
Help the business managers determine which proposals they can afford to produce.

Implement `create_tasting_shortlist(recipes, spending_limit)` to select _affordable_ proposals and calculate their remaining allowances.
The spending limit is a non-negative integer supplied separately from the recipes.
All costs, spending limits, and remaining allowances use the same units.

The `estimate_production_cost(recipe)` function is supplied in `stand_support.py` and already imported into your solution file.
Use it once for each recipe to obtain that recipe's total ingredient and preparation cost.
The calculator is deliberately small here, but stands in for a production service whose work should not be repeated unnecessarily.

Include recipes whose costs are less than or equal to the spending limit.
Return a list of `(flavor_name, remaining_allowance)` [tuples][tuples] in input order, where the remaining allowance is the limit minus that recipe's cost.
The limit applies independently to each recipe, not to a running total across the list.

```python
>>> recipes = [
...     {"name": "Brown Crunch", "ingredients": {"crumbs": 3}, "preparation_cost": 0},
...     {"name": "Silence Cherry", "ingredients": {"cherries": 2}, "preparation_cost": 9},
...     {"name": "Goat Cookie", "ingredients": {"goats": 0, "cookies": 0}, "preparation_cost": 0},
... ]
>>> create_tasting_shortlist(recipes, 10)
[('Brown Crunch', 7), ('Goat Cookie', 10)]
```

Zero-cost recipes and recipes exactly at the spending limit are included.
Keep repeated proposals even if their names match, and leave the recipes unchanged.
An empty recipe list returns an empty list.
This task is not about checking ingredient _stock_: a recipe can be affordable while still requiring a resupply.

## 4. Find a supplier

The stand prefers ingredient suppliers who deliver on time and keep all Mango Cats inside their designated carriers.
Management has already ranked them.
Your job is to follow that order, even when another supplier offers a cheaper quote.
Implement `find_supplier(ingredient, suppliers)` to return the first available quote for an ingredient together with the supplier's name.

Each supplier is represented as a dictionary with a `name` and a nested `prices` dictionary.
Price entries are non-negative integers or [`None`][none].
A missing ingredient key or a value of `None` means that supplier cannot currently offer it.
A quote of `0` is valid.

Return a `(supplier_name, quote)` tuple as soon as a quote is found, and stop searching.
Remember to choose in _preference_ order, even if a later supplier is cheaper.
Return `None` when there is no quote, including when the supplier list is empty.
Leave the supplied records unchanged.

```python
>>> suppliers = [
...     {"name": "Cat Collective", "prices": {"cats": None}},
...     {"name": "Mango Menagerie", "prices": {"cats": 8}},
...     {"name": "Discount Caterwauling", "prices": {"cats": 3}},
... ]
>>> find_supplier("cats", suppliers)
('Mango Menagerie', 8)
>>> find_supplier("goats", suppliers) is None
True
```

## 5. Build the preparation queue

For better or worse, our awkward little stand is ready for its grand opening.
But its planning software still can’t tell the staff how many scoops of each flavor to prepare.
It needs your help to deal with all the anticipated requests for delicious flavors.

Each order has:

- `flavor`: a string naming the requested flavor.
- `scoops`: a positive integer quantity.
- `cancelled`: a [boolean][booleans] indicating whether the order was cancelled.

Orders arrive through a supplied `OrderSource` object, provided by `stand_support.py`.
Its `next_order()` method advances to the next order and returns its dictionary, or `None` once the source is exhausted.
You do not need to implement the source, a [generator][generators], or an [iterator][iterators].

You do need to implement `build_preparation_queue(order_source)` to read until exhaustion and return a dictionary of total scoops needed for each active flavor.
Ignore cancelled orders and combine repeated active flavors.
A cancelled order does not end the source, and it does not undo other orders for that flavor.
Make sure to retrieve each order only once and leave the order dictionaries unchanged.

```python
>>> from stand_support import OrderSource
>>> source = OrderSource([
...     {"flavor": "Goat Cookie", "scoops": 2, "cancelled": False},
...     {"flavor": "Mango Cats", "scoops": 4, "cancelled": True},
...     {"flavor": "Goat Cookie", "scoops": 3, "cancelled": False},
... ])
>>> build_preparation_queue(source)
{'Goat Cookie': 5}
>>> build_preparation_queue(source)
{}
```

An empty source or a source containing only cancelled orders returns an empty dictionary.
The source is consumed through the process of building the preparation queue.
Calling the function again on the exhausted source returns an empty dictionary.

## Optional challenge: try a comprehension

Comprehensions aren't needed to complete the five required tasks.
Once your functions pass the tests, try rewriting `create_tasting_shortlist()` using a [list comprehension][list-comprehensions] and an assignment expression.

Keep the behavior unchanged and rerun the same tests.
Then compare it with your loop version: which makes your intent clearer?
Aim for clarity rather than fewer lines.

[ai-weirdness]: https://www.aiweirdness.com/generated-ice-cream-flavors-now-its-18-05-17/
[assignment-expressions]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[booleans]: https://docs.python.org/3/library/stdtypes.html#boolean-values
[dictionaries]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[generators]: https://docs.python.org/3/glossary.html#term-generator
[integers]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
[iterators]: https://docs.python.org/3/glossary.html#term-iterator
[list-comprehensions]: https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
[lists]: https://docs.python.org/3/library/stdtypes.html#lists
[none]: https://docs.python.org/3/library/constants.html#None
[sets]: https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
[str-title]: https://docs.python.org/3/library/stdtypes.html#str.title
[strings]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[tuples]: https://docs.python.org/3/library/stdtypes.html#tuples
