# Introduction

## Walrus Operator

An [assignment expression][assignment-expressions] uses `:=` to bind a name to an _evaluated_ expression (value).
It is often called the *walrus operator* because of its appearance.
Unlike an ordinary [assignment statement][assignment-statements], an `assignment expression` can participate in — or be contained by a larger expression, such as a condition.

This is quite useful when a calculation, transformation, or lookup supplies a value needed both for a decision and for any work that follows.
Retaining the result can avoid repeated calculation or preserve an item retrieved from a changing source.
This same pattern can retain useful evidence when a check fails or when a match succeeds when searching through alternatives.

Assignment expressions fit naturally into `if` and `elif` conditions, where a checked value is needed in the selected branch.
Parentheses determine which part of an expression supplies the assigned value to the name.

```python
if (result := calculate()) > limit:
    print(result)

if result := calculate() > limit:
    print(result)
```

The first condition binds the calculated result _before_ comparing it.
The second condition binds the comparison's _boolean_ result.

Assignment expressions are also useful in `while` conditions that repeatedly retrieve a value, such as reading measurements from a weather sensor's data stream.
Suppose `get_next_reading()` returns the next temperature, or `None` when the stream ends:

```python
while (reading := get_next_reading()) is not None:
    record_reading(reading)
```

A temperature of zero is a valid reading, so we check explicitly for `None`.
Each retrieved reading is retained and passed to `record_reading()` without advancing the stream a second time.

In [comprehensions][list-comprehensions], assignment expressions can retain an intermediate result for both filtering and output:

```python
scores = [3, 8, 12]
passing_scores = [total for score in scores if (total := score + 2) >= 10]

# passing_scores is [10, 14]
```

The filter assigns `total` before the output uses it, even though the output appears first in the comprehension.

Ordinary assignment remains a good choice when it reads more clearly.
The purpose of an assignment expression is to keep a useful intermediate result beside the decision that needs it, not to compress every operation into fewer lines.

[assignment-expressions]: https://docs.python.org/3/reference/expressions.html#assignment-expressions
[assignment-statements]: https://docs.python.org/3/reference/simple_stmts.html#assignment-statements
[list-comprehensions]: https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
