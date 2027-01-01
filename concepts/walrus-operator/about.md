# About

At first glance, the [assignment expression operator][assignment-expressions] (`:=`)—nicknamed the *walrus operator* for its resemblance to the animal—might not seem particularly useful.
For many operations, ordinary assignment is all you need.
But when you need to calculate or retrieve a value, check it, and then use that same value _again_, the walrus lets you name the intermediate result directly inside an expression.

An [*expression*][expressions] evaluates to a value: `price * quantity`, `recipe["name"]`, and `clean_up_whitespace()` are all expressions.
An ordinary [assignment statement][assignment-statements], such as `cost = price * quantity`, evaluates the expression on the right and binds its result to a name on the left.
An *assignment expression* does both jobs: it binds a name **and evaluates to the assigned value**, allowing that value to participate in a larger expression.

## Naming and Checking a Result

Our unusual flavor names come courtesy of [Janelle Shane’s AI Weirdness][ai-weirdness].

Suppose an ice-cream stand receives a suggested flavor name.
Before adding it to the menu, we remove surrounding whitespace and check that something remains.
With ordinary assignment, naming the cleaned result and checking it are separate steps:

```python
suggestion = "  Pumpkin Trash Break  "
menu = []

flavor = suggestion.strip()
if flavor:
    menu.append(flavor)

# menu is now ["Pumpkin Trash Break"]
```

An assignment expression brings those steps together:

```python
suggestion = "  Pumpkin Trash Break  "
menu = []

if flavor := suggestion.strip():
    menu.append(flavor)

# menu is now ["Pumpkin Trash Break"]
```

Here, `suggestion.strip()` produces the cleaned string, `:=` binds it to `flavor`, and `if` tests that same string.
If the suggestion contains only whitespace, the cleaned result is an empty string, so nothing is added to `menu`.
Both versions clean the suggestion once.
The walrus keeps the intermediate assignment alongside the decision that uses it.

## Walruses Help Avoid Repeated Work

For our ice-cream stand, estimating a recipe's production cost can involve substantial processing: checking ingredient quantities, supplier prices, and preparation time.
That work consumes CPU time, so repeating the calculations unnecessarily makes our program less efficient.
We need the estimate both to check the budget _and_ record the approved cost.
Binding the result to a name lets us reuse it without repeating the heavy work.

Suppose `estimate_production_cost(recipe)` performs those calculations and returns a number.
We have a `budget` and an `approved_costs` dictionary in which to record affordable flavors.
Ordinary assignment lets us calculate the cost once:

```python
cost = estimate_production_cost(recipe)
if cost <= budget:
    approved_costs[recipe["name"]] = cost
```

An assignment expression lets us retain the same result _inside_ the condition:

```python
if (cost := estimate_production_cost(recipe)) <= budget:
    approved_costs[recipe["name"]] = cost
```

Both versions perform the calculation once.
The walrus does not make the calculation itself faster.
It lets us retain and reuse the result.
Compare them with this version, which repeats the work for an approved recipe:

```python
# Avoid calculating the same estimate again just to record it.
if estimate_production_cost(recipe) <= budget:
    approved_costs[recipe["name"]] = estimate_production_cost(recipe)
```

## Grouping with Parentheses

In the cost example, the parentheses determine which value is bound to `cost`:

```python
if (cost := estimate_production_cost(recipe)) <= budget:
    approved_costs[recipe["name"]] = cost
```

Python first evaluates the parenthesized assignment expression, binding the estimated cost to `cost`.
It then compares that value with `budget`.

Without those parentheses, the meaning changes:

```python
# The comparison happens first, so `cost` receives True or False.
if cost := estimate_production_cost(recipe) <= budget:
    approved_costs[recipe["name"]] = cost
```

The comparison groups more tightly than `:=`, so its boolean result is what gets assigned.
Use parentheses to make clear which part of the expression supplies the value you want to retain.

## Retrieving and Processing Data in Batches

The stand also receives batches of flavor suggestions for review.
Suppose a supplied `get_next_batch()` function returns the _next batch_ each time it is called, or `None` when there are no more batches.
A batch is a list of suggestions, and an empty list is still a batch to process.
And the stand has a `process_batch(batch)` function that handles one batch at a time.

Here, retrieving a value advances the source data.
Calling `get_next_batch()` again in a loop body would retrieve a _different_ batch, rather than the one we just checked.

With ordinary assignment, we would retrieve a batch before the loop and retrieve the next one at the end of each iteration:

```python
batch = get_next_batch()
while batch is not None:
    process_batch(batch)
    batch = get_next_batch()
```

An assignment expression puts retrieval and stop condition together, clarifying what is happening:

```python
while (batch := get_next_batch()) is not None:
    process_batch(batch)
```

Each batch is retrieved once and passed to `process_batch()` once.
The next condition check retrieves the next batch, and the loop stops when that call returns `None`.
The explicit `is not None` comparison allows an empty batch through instead of treating it as the end of the source.

Parentheses matter here too:

```python
# The comparison happens first, so `batch` receives True or False.
while batch := get_next_batch() is not None:
    process_batch(batch)
```

Without grouping the assignment expression, we would pass `True` to `process_batch()` rather than the retrieved batch.
The same principle applies in both `if` and `while`: bind the value you need, then test it.

## Keeping the Evidence of a Decision

Sometimes we need more than a yes-or-no answer.
If the stand cannot make a flavor because of missing inventory, we should be able to explain which ingredients are missing.
An assignment expression can retain the evidence that triggered the "no" decision.

### Reporting Every Missing Ingredient

Suppose the ingredients required for the `Mango Cats` flavor and the ingredients currently available are represented as sets.
Set difference finds all the missing ingredients for us:

```python
required_ingredients = {"mangoes", "cream", "cats", "sugar"}
available_ingredients = {"mangoes", "cream"}

if missing := required_ingredients - available_ingredients:
    print("Missing ingredients:", sorted(missing))

# Missing ingredients: ['cats', 'sugar']
```

An empty difference means everything is available, and we can make the flavor.
A nonempty difference both triggers the report and supplies its details.
The calculation need not be expensive for retaining its result to be useful.

### Stopping at the First Missing Ingredient

For a quick availability check, we might instead stop as soon as we find a missing ingredient.
Here, the required ingredients are a list, so we check them in the listed order:

```python
required_ingredients = ["mangoes", "cats", "cream", "sugar"]
available_ingredients = {"mangoes", "cream"}

if not all(
    (checked := ingredient) in available_ingredients
    for ingredient in required_ingredients
):
    print("Missing ingredient:", checked)

# Missing ingredient: cats
```

The generator expression above supplies one membership check at a time to `all()`.
Each check binds the ingredient to `checked` before testing its availability.
`all()` stops at the first false result, so when the `if` body runs, `checked` refers to the ingredient that failed the check.
The missing `cat` is all the evidence we need for the report — the remaining ingredients don't need to be checked.

If every ingredient is available, `all()` returns `True` and no report is printed.
An empty requirements list also produces no report.
We only use `checked` in the branch where a missing ingredient has actually been found.

Unlike set difference, this check does not collect every missing ingredient.
Consider whether the task needs a complete report or an early answer with the first piece of evidence.

## Trying Alternatives Only When Needed

Say a customer asks for `Mango Cats`, but the stand might not have any ready to serve.
Before disappointing them, we can look for a substitute.
We should only search for that alternative if the requested flavor is unavailable.

Suppose `find_available_flavor(requested_name)` returns the requested flavor's inventory record, or `None` if it is unavailable.
A separate `choose_substitute(requested_name)` function looks for a suitable alternative and also returns a record or `None`.
The stand's `offer_flavor(flavor)` function uses the selected record to make an offer to the customer.

With ordinary assignment, we can keep the substitute search inside an `else`:

```python
flavor = find_available_flavor(requested_name)
if flavor is not None:
    offer_flavor(flavor)
else:
    flavor = choose_substitute(requested_name)
    if flavor is not None:
        offer_flavor(flavor)
    else:
        print("Sorry, no suitable flavor is available.")
```

Assignment expressions let us express the same sequence with `if` and `elif`:

```python
if (flavor := find_available_flavor(requested_name)) is not None:
    offer_flavor(flavor)
elif (flavor := choose_substitute(requested_name)) is not None:
    offer_flavor(flavor)
else:
    print("Sorry, no suitable flavor is available.")
```

If the first lookup succeeds, Python runs its branch and skips the remaining alternatives.
Only when that lookup returns `None` does Python evaluate the `elif` condition and search for a substitute.
In either successful branch, `flavor` refers to the record returned by that branch's lookup.

Both versions search only as far as needed.
The assignment expressions keep each lookup beside its decision without adding another level of nesting for the fallback.
Moving both lookups above the conditions would also remove that nesting, but would search for a substitute even when the requested flavor was available.

## Keeping a Successful Candidate

The stand's flavor generator sometimes suggests a name that is already on the menu.
For each new flavor variation, we need an _unused_ name.
Suppose our naming rule is to append a space and a number to the suggested name, starting at `1` and choosing the first unused number.

With ordinary assignment, we construct a candidate before the loop and update it whenever its name is already taken:

```python
base_name = "Silence Cherry"
menu_names = {"Silence Cherry 1", "Silence Cherry 2", "Silence Cherry 4"}
number = 1

candidate = base_name + " " + str(number)
while candidate in menu_names:
    number += 1
    candidate = base_name + " " + str(number)

print(candidate)
# Silence Cherry 3
```

An assignment expression lets us construct and check each candidate in the loop condition:

```python
base_name = "Silence Cherry"
menu_names = {"Silence Cherry 1", "Silence Cherry 2", "Silence Cherry 4"}
number = 1

while (candidate := base_name + " " + str(number)) in menu_names:
    number += 1

print(candidate)
# Silence Cherry 3
```

Each condition check constructs a name, binds it to `candidate`, and tests whether it is already taken.
If it is, the loop increments `number` so the next check tries another name.
When the check finds an unused name, the loop body does not run again—but the assignment has already happened.
`candidate` therefore retains the successful name after the loop.

That is useful even when the first candidate succeeds and the loop body never runs.
In this example, neither version changes `menu_names`; we have selected a name, not added it to the menu yet.

## Naming Intermediate Results in Comprehensions

A comprehension rearranges the iteration, calculation, and selection from a loop into an expression that builds a collection.
An assignment expression lets us keep an intermediate assignment as part of that rearrangement.

Returning to the production-cost example, this time we check a list of `recipes` against our `budget`.
Here is the ordinary loop:

```python
approved_costs = {}

for recipe in recipes:
    # Calculate and name the intermediate result.
    cost = estimate_production_cost(recipe)
    if cost <= budget:
        # Reuse that result in the output.
        approved_costs[recipe["name"]] = cost
```

The `dictionary comprehension` keeps the same calculation, selection, and output:

```python
approved_costs = {
    recipe["name"]: cost  # <-- Reuse the already calculated cost in the output.
    for recipe in recipes
    if (cost := estimate_production_cost(recipe)) <= budget
}
```

For each `recipe`, Python evaluates the filter _before_ evaluating the output expression.
The filter calculates and binds `cost`, then checks it against the budget.
Only recipes that pass the check contribute an entry to the final `approved_costs`.
Although the output appears first in the comprehension, `cost` has _already been assigned_ by the time that output is evaluated.

Without retaining an intermediate result, we might write:

```python
# This repeats the calculation for every approved recipe.
approved_costs = {
    recipe["name"]: estimate_production_cost(recipe)
    for recipe in recipes
    if estimate_production_cost(recipe) <= budget
}
```

Both the ordinary loop and the walrus version avoid that duplicate processing.
The walrus supplies the intermediate assignment that the ordinary loop assigns on its own line.

### Which Names Remain Available for Later?

The comprehension's iteration variable (`recipe`) stays local to the comprehension.
However, a name bound by an assignment expression belongs to the _containing scope_ instead.
Two different rules — even though both names appear inside the same comprehension.

Think of `cost` as a name belonging to the surrounding scope, which the comprehension can access and update.
Each time the assignment expression runs, it binds the newly calculated value to that name.
The _name_ belongs outside — the _assignment_ happens inside.
This does not initialize `cost` before the comprehension starts its iteration.

This smaller example makes the distinction visible:

```python
prices = [4, 7, 12]

affordable = [
    cost
    for price in prices
    if (cost := price * 2) <= 15
]

# The iteration variable `price` stays inside the comprehension.
# The walrus-bound name `cost` belongs to the surrounding scope.
print(affordable)  # <-- [8, 14]
print(cost)        # <-- 24
```

The final calculation binds `24` to `cost`, even though that value fails the filter.
The retained value is the last one assigned, not necessarily the last one included in the result.
If the input were empty, the assignment expression would never run, so it would not create or update the `cost` binding.

Use a comprehension when the result is clearer than the corresponding loop format.
An assignment expression can make the intermediate calculation fit naturally, but it does not make every loop worth compressing.
Consider readability and clarity when reaching for either comprehensions or the walrus.

[ai-weirdness]: https://www.aiweirdness.com/generated-ice-cream-flavors-now-its-18-05-17/
[assignment-expressions]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[assignment-statements]: https://docs.python.org/3/reference/simple_stmts.html#assignment-statements
[expressions]: https://runestone.academy/ns/books/published/fopp/SimplePythonData/StatementsandExpressions.html
