"""Adapt selected canonical operations to the established Python linked-list API.

The metadata retains published method names, ordering, and default-constructor
checks; input values and ordinary expectations still come from canonical data.
The template retains the established Python exception type and message.
Python-only inputs/assertion sequences live in additional-test-cases.json.
"""

# UUID: (original method position, method suffix, use LinkedList() with no args).
CANONICAL_CASES = {
    "962d998c-c203-41e2-8fbd-85a7b98b79b9": (0, "empty_list_has_len_zero", True),
    "9760262e-d7e4-4639-9840-87e2e2fbb115": (1, "singleton_list_has_len_one", False),
    "d9955c90-637c-441b-b41d-8cfb48e924a8": (
        2,
        "non_empty_list_has_correct_len",
        False,
    ),
    "930a4a5c-76f6-47ec-9be3-4e70993173a1": (3, "error_on_empty_list_head", True),
    "43255a50-d919-4e81-afce-e4a271eaedbd": (4, "singleton_list_has_head", False),
    "48353020-e25d-4621-a854-e35fb1e15fa7": (
        5,
        "non_empty_list_has_correct_head",
        False,
    ),
    "0c3966db-58f9-4632-b94c-8ea13e54c2c8": (10, "error_on_empty_list_pop", True),
    "b97d00b6-2fab-435d-ae74-3233dcc13698": (
        14,
        "empty_linked_list_to_list_is_empty",
        True,
    ),
    "eedeb95f-b5cf-431d-8ad6-5854ba6b251c": (
        16,
        "non_empty_linked_list_to_list_is_list_with_all_elements",
        False,
    ),
    "5e6c1a3d-e34b-46d3-be59-3f132a820ed5": (
        17,
        "reversed_empty_list_is_empty_list",
        False,
    ),
    "93c87ed3-862a-474f-820b-ba3fd6b6daf6": (
        18,
        "reversed_singleton_list_is_same_list",
        False,
    ),
}


def _leaves(cases):
    for case in cases:
        if "cases" in case:
            yield from _leaves(case["cases"])
        else:
            yield case


def adapt_cases(cases, additional_cases):
    """Merge canonical and track cases in their original Python test order."""
    adapted = []
    for case in _leaves(cases):
        position, name, default_constructor = CANONICAL_CASES[case["uuid"]]
        operations = case["input"]["operations"]
        if [op["operation"] for op in operations] == ["reverse", "toList"]:
            # Preserve the existing list(sut.reversed()) call shape.
            operations = [dict(operations[1], operation="reversedToList")]
        else:
            operations = [
                (
                    dict(op, operation="head")
                    if op["operation"] == "peek"
                    and isinstance(op.get("expected"), dict)
                    else op
                )
                for op in operations
            ]
        adapted.append(
            dict(
                case,
                position=position,
                test_name=name,
                default_constructor=default_constructor,
                input=dict(case["input"], operations=operations),
            )
        )

    combined = adapted + additional_cases
    positions = [case["position"] for case in combined]
    names = [case["test_name"] for case in combined]
    if len(set(positions)) != len(positions) or len(set(names)) != len(names):
        raise ValueError("Linked-list case positions and test names must be unique")
    return sorted(combined, key=lambda case: case["position"])
