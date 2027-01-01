# Design

## Goal

Teach assignment expressions as a way to name a value inside an expression so that a decision and its subsequent work can reuse the same result.
The exercise remains WIP for maintainer feedback on its teaching scope, story, helpers, and contracts.

## Story

An automated ice-cream stand produces enthusiastic but questionable flavor suggestions.
Its staff need usable labels, separate ingredient and affordability checks, resupply options, and an accurate preparation tally.
The current story is intentionally light while the tasks are reviewed.
Borrowed flavor names and story inspiration are credited to [Janelle Shane's AI Weirdness][ai-weirdness].

## Shared Introduction

The exercise introduction is generated from `concepts/walrus-operator/introduction.md` through `.docs/introduction.md.tpl`.
Edit the concept source, then regenerate the exercise copy from the repository root:

```sh
bin/configlet generate --exercise awkward-ice-cream-stand --update --yes
```

Keep the story and task-specific guidance in the instructions rather than maintaining a separate technical introduction.

## Learning Objectives

- Bind and test a normalized value, then reuse it for ordered deduplication and output.
- Retain the missing-ingredient evidence that explains a production decision.
- Calculate a cost once and reuse it for both a comparison and a derived result.
- Distinguish explicit `None` checks from truth testing, including valid zero quotes.
- Stop a preference-ordered search after retaining its first available result.
- Retain each item from a stateful source and process that item rather than retrieving another one accidentally.
- Group assignment expressions so the bound value is the desired result rather than a boolean comparison.

## Prerequisites

The direct prerequisites are `classes`, `dict-methods`, `list-methods`, `sets`, and `string-methods`.
Their existing dependencies cover loops, conditionals, comparisons, numbers, lists, dictionaries, and tuples.
Students use the supplied `OrderSource` through a method call but do not implement a class or an iterator.
No generator or itertools prerequisite is added.
Review placement with maintainers before promotion from WIP.

## Tasks and Contracts

1. `prepare_flavor_labels(suggestions)` returns cleaned, nonempty labels without duplicates in first-seen order.
2. `check_ingredient_stock(recipes, available_ingredients)` returns ready names and complete missing-ingredient evidence.
3. `create_tasting_shortlist(recipes, spending_limit)` returns affordable names and remaining per-recipe allowances.
4. `find_supplier(ingredient, suppliers)` returns the first available supplier and quote, or `None`.
5. `build_preparation_queue(order_source)` combines quantities for active orders until the source is exhausted.

The instructions define the full input and output contracts.
All five functions are independently testable and need not call each other.
Stock and affordability are separate decisions, and stock is checked without quantities or depletion.
The supplied production-cost calculator uses explicit ingredient costs and preparation cost, with no artificial delays or heavy computation.
Optional recipe notes supply context without affecting either decision.

The first task extends the concept document's single-label example with punctuation, title-casing, ordered processing, and deduplication.
The shortlist extends single-recipe approval with iteration and a derived output.
Supplier search uses an ordered collection rather than reproducing the concept document's two-branch fallback.
Order processing accumulates active quantities instead of merely processing every retrieved batch.

## Supplied Files

`stand_support.py` contains the calculator and order source, and `flavor_data.py` contains varied ancillary test data.
Both are listed under `files.editor` so they are available read-only in the online editor and included in the test environment.
Both are also listed under `files.invalidator` so changes to either dependency can mark existing solutions as out of date.
The copied source uses no external libraries or itertools.

## Tests

Use `unittest.TestCase`, numbered subtest variations, and the track's task markers.
Vary flavor and supplier names, ingredients, collection sizes, prices, budgets, ordering, and scoop quantities rather than relying on the seven-flavor story dataset.
Cover zero and exact-limit costs, absent and explicit-None quotes, repeated proposals, cancellations before later valid orders, exhaustion, and unchanged input data.
The order source's cursor is deliberately consumed, while the underlying order records remain unchanged.

Tests enforce the published behavior, not assignment-expression syntax or a preferred implementation.
A separate ordinary-assignment solution is expected to pass.
The cost-work guard observes the supplied calculator, independent of the student's import spelling.
Its purpose is to catch repeated calculator work, not to claim an end-to-end performance improvement.

## Optional Challenge

Refactor the tasting-shortlist function into a list comprehension with an assignment expression and rerun the same tests.
Comprehensions are not required for the five main tasks, and no syntax inspection is added.
Students should compare readability rather than treating shorter code as automatically better.

## Out of Scope

- Implementing an AI model, randomness, networking, or interactive input.
- Ingredient quantities, inventory depletion, and cumulative recipe scheduling.
- Input validation and new exception contracts.
- Implementing generators, iterators, itertools workflows, or student-defined order-source classes.
- Enforcing `:=`, comprehensions, or particular internal data structures through source inspection.

[ai-weirdness]: https://www.aiweirdness.com/generated-ice-cream-flavors-now-its-18-05-17/
