from math import isclose, isqrt


def _factor_pairs(number):
    for factor in range(1, isqrt(number) + 1):
        if number % factor == 0:
            yield factor, number // factor
            if factor * factor != number:
                yield number // factor, factor


def _possible_dimensions(puzzle):
    if "rows" in puzzle and "columns" in puzzle:
        return [(puzzle["rows"], puzzle["columns"])]
    if "pieces" in puzzle:
        return _factor_pairs(puzzle["pieces"])
    if puzzle.get("inside", 0) > 0:
        return [(r + 2, c + 2) for r, c in _factor_pairs(puzzle["inside"])]
    if "border" in puzzle:
        border = puzzle["border"]
        dimensions = [(1, border), (border, 1)]
        if border % 2 == 0:
            total = border // 2 + 2
            dimensions.extend((r, total - r) for r in range(2, total - 1))
        return dimensions
    if "aspect_ratio" in puzzle:
        ratio = puzzle["aspect_ratio"]
        if "rows" in puzzle:
            return [(puzzle["rows"], round(puzzle["rows"] * ratio))]
        if "columns" in puzzle:
            return [(round(puzzle["columns"] / ratio), puzzle["columns"])]
    if puzzle.get("format") == "square" or puzzle.get("aspect_ratio") == 1:
        if "rows" in puzzle or "columns" in puzzle:
            side = puzzle.get("rows", puzzle.get("columns"))
            return [(side, side)]
    if puzzle.get("inside") == 0:
        if "rows" in puzzle and puzzle["rows"] > 2:
            return [(puzzle["rows"], c) for c in (1, 2)]
        if "columns" in puzzle and puzzle["columns"] > 2:
            return [(r, puzzle["columns"]) for r in (1, 2)]
        if "aspect_ratio" in puzzle:
            ratio = puzzle["aspect_ratio"]
            return [(r, round(r * ratio)) for r in (1, 2)] + [
                (round(c / ratio), c) for c in (1, 2)
            ]
        if puzzle.get("format") == "square":
            return [(1, 1), (2, 2)]
    if "rows" in puzzle and puzzle.get("format") == "portrait":
        return [(puzzle["rows"], c) for c in range(1, puzzle["rows"])]
    if "columns" in puzzle and puzzle.get("format") == "landscape":
        return [(r, puzzle["columns"]) for r in range(1, puzzle["columns"])]
    raise ValueError("Insufficient data")


def _complete_data(rows, columns):
    pieces = rows * columns
    inside = max(rows - 2, 0) * max(columns - 2, 0)
    return {
        "pieces": pieces,
        "border": pieces - inside,
        "inside": inside,
        "rows": rows,
        "columns": columns,
        "aspect_ratio": columns / rows,
        "format": (
            "portrait"
            if columns < rows
            else "landscape" if columns > rows else "square"
        ),
    }


def jigsaw_data(puzzle):
    if "aspect_ratio" in puzzle and "format" in puzzle:
        ratio = puzzle["aspect_ratio"]
        orientation = (
            "portrait" if ratio < 1 else "landscape" if ratio > 1 else "square"
        )
        if orientation != puzzle["format"]:
            raise ValueError("Contradictory data")
    matches = {}
    for rows, columns in _possible_dimensions(puzzle):
        if rows < 1 or columns < 1:
            continue
        complete = _complete_data(rows, columns)
        if all(
            (
                isclose(value, complete[key])
                if key == "aspect_ratio"
                else value == complete[key]
            )
            for key, value in puzzle.items()
        ):
            matches[rows, columns] = complete
    if not matches:
        raise ValueError("Contradictory data")
    if len(matches) > 1:
        raise ValueError("Insufficient data")
    return next(iter(matches.values()))
