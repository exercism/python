# Hints

## 1. Prepare flavor labels

- [`str.strip()`][str-strip] accepts a string of individual characters to remove from both ends.
- [`str.title()`][str-title] supplies the required capitalization behavior.
- Normalize a label before checking whether it is empty or already included.
- An [assignment expression][assignment-expressions] can retain the cleaned label for the decision and the output.
- A [list][lists] preserves first-seen order; a [set][sets] alone does not provide that contract.

## 2. Check today's ingredient stock

- Iterating over a [dictionary][dictionaries] supplies its keys, which here are ingredient names.
- [Set difference][set-difference] can identify required names absent from the available stock.
- An assignment expression can retain a nonempty difference for the missing-ingredient report.
- Keep the ready names in a separate list as you process recipes in order.
- A free ingredient still has to be present, and this task does not deduct stock or calculate budgets.

## 3. Prepare a tasting shortlist

- Use the supplied `estimate_production_cost()` helper to calculate each recipe's cost once.
- The same cost is needed for both the affordability check and the remaining allowance.
- Group the assignment expression with parentheses so its name receives the cost rather than a [boolean][booleans] comparison result.
- Apply the full spending limit independently to each recipe.
- Include zero-cost and exact-limit recipes, and preserve repeated proposals.

## 4. Find a supplier

- A dictionary's [`.get()`][dict-get] method can return [`None`][none] when the ingredient key is absent.
- Use an explicit `None` check so a quote of zero is accepted.
- Retain the quote when checking it, then return that value together with the supplier name.
- Return as soon as an available quote is found rather than sorting prices or inspecting later suppliers.

## 5. Build the preparation queue

- Call the supplied source's `next_order()` method to retrieve one order at a time.
- An assignment expression can keep retrieval and the exhaustion check together in a [`while`][while-statements] condition.
- Use parentheses and compare the retrieved record explicitly with `None`.
- Skip cancelled orders without ending the loop or subtracting scoops from other orders.
- A dictionary can accumulate quantities using an existing total or zero for a new flavor.
- Do not retrieve a second order in the body just to process the first one.

## Optional challenge

- Start from your working tasting-shortlist loop and identify its iteration, calculation, filter, and output.
- The output of a comprehension is written first, but its filter runs before an output item is produced.
- Retain the calculated cost in the filter and reuse it in the tuple you produce.

[assignment-expressions]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[booleans]: https://docs.python.org/3/library/stdtypes.html#boolean-values
[dict-get]: https://docs.python.org/3/library/stdtypes.html#dict.get
[dictionaries]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[lists]: https://docs.python.org/3/library/stdtypes.html#lists
[none]: https://docs.python.org/3/library/constants.html#None
[set-difference]: https://docs.python.org/3/library/stdtypes.html#frozenset.difference
[sets]: https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
[str-strip]: https://docs.python.org/3/library/stdtypes.html#str.strip
[str-title]: https://docs.python.org/3/library/stdtypes.html#str.title
[while-statements]: https://docs.python.org/3/reference/compound_stmts.html#while
