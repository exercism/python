# Representations

The [Python representer][representer] processes and normalizes student solutions into a more "generic" form:

- Code is converted to an abstract syntax tree (AST) using the [Python AST module][python-ast].
- Final AST is converted to a string without whitespace or indentation, and output as `representation.txt`.
- For troubleshooting purposes, `representation.out` includes starting AST, edited AST, and a code representation with normalizations applied.

- Removals:
    - typehints (_including typehints in dataclasses, see Normalizations below_)
    - `print()` statements
    - `if __name__ == "__main__"` blocks
    -  comments
    -  docstrings

-  Replacements:
    - user-defined names are replaced with placeholders (_including function names, parameters, and variables in lambdas_)

- Normalizations:
  - stringquotes `'` are changed to `"` (_doublequotes_), unless escapes are needed, then they remain unchanged.
  - number literals have any underscores removed and scientific notation is calculated by place:
    - **66_777_888_433** is converted to 66777888433
    - **1_999_878_473.66** is converted to 1999878473.66
    - **77_555_998_125.445_779** is converted to 77555998125.44579
    - **44_573_123.445_312+123_674.889_12j** is converted to 44573123.445312 + 123674.88912j
    - **1e6** is converted to 1000000.0 # <-- 1000000
    - **1e2+.23** is converted to 100.0 + 0.23 # <-- 100.23
    - **1e2+1_23e0+4.4e-1** is converted to 100.0 + 123.0 + 0.44 # <-- 223.44
    - **7e6+7e5+5e4+9.98e2+4.45_779e-1** is converted to 7000000.0 + 700000.0 + 50000.0 + 998.0 + 0.445779 # <-- 7750998.445779
    - **(7e6+7e5+5e4+9.98e1+4.457_79e-1)+(1e2+1.23e1+4.444_23e-1)*1*j** is converted to (7000000.0 + 700000.0 + 50000.0 + 99.8 + 0.445779 + (100.0 + 12.3 + 0.444423) * 1j)  # <-- 7750100.245779+112.744423j
  - functions and classes that have empty bodies after docstring removal have `pass` assigned to the body.
  - dataclasses that have type hinted but unassigned data members have those data members assigned `None` as a value.
  - See the docstring starting on [line 153 of `normalizer.py`][normalizer-py-docstring] for more details.

[representer]: https://github.com/exercism/python-representer/tree/main/representer
[normalizer-py-docstring]: https://github.com/exercism/python-representer/blob/fbdf9e30c3e8298accd63e4758c4d895a2f29f3a/representer/normalizer.py#L153
[python-ast]: https://docs.python.org/3/library/ast.html#module-ast
