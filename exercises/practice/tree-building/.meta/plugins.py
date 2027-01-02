"""Preserve the established Python test names, ordering, and error messages.

Canonical input and expected tree data remain authoritative for selected cases.
The two historical Python tree arrangements live in additional-test-cases.json.
"""

from collections import deque

# UUID: (original method position, published method suffix).
CANONICAL_CASES = {
    "761790a3-4c27-461a-b4e9-8bce8ccee5a1": (0, "empty_list_input"),
    "dcc89dc3-eb39-4f26-a3cd-964e607c95ff": (1, "one_node"),
    "dcdb80f0-e5da-43e1-8b8d-6f307be89c0e": (2, "three_nodes_in_order"),
    "2ff5b8f8-d95e-401e-9359-233919488d22": (3, "three_nodes_in_reverse_order"),
    "de798d3b-8905-4446-a114-a0dd2476d945": (4, "more_than_two_children"),
    "9ed09df2-8fd6-4e37-aa37-e7753c057a1a": (7, "root_node_has_parent"),
    "8755a2c4-2c6b-4396-b155-b5bf4b6bc280": (8, "no_root_node"),
    "c6f51bd7-3608-4390-b446-dfd1bcbf3ddc": (9, "non_continuous"),
    "1f3d1b50-4494-4b22-b88a-68f32f7d321d": (10, "cycle_directly"),
    "ac568b50-3f9b-4cb4-b602-e0eb13de4269": (11, "cycle_indirectly"),
    "cf954b21-3cef-420c-8e72-d19547505e1f": (12, "higher_id_parent_of_lower_id"),
}

# These historical messages deliberately differ from canonical error strings.
ERROR_DETAILS = {
    "root_node_has_parent": (
        "Node parent_id should be smaller than its record_id.",
        "Root parent_id should be equal to record_id(0)",
    ),
    "no_root_node": (
        "Record id is invalid or out of order.",
        "Record with record_id 0 (root) is missing",
    ),
    "non_continuous": (
        "Record id is invalid or out of order.",
        "Record with record_id 3 is missing",
    ),
    "cycle_directly": (
        "Only root should have equal record and parent id.",
        "Cycle caused by Record 2 with parent_id pointing to itself",
    ),
    "cycle_indirectly": (
        "Node parent_id should be smaller than its record_id.",
        "Cycle caused by Record 2 with parent_id(6) greater than record_id(2)",
    ),
    "higher_id_parent_of_lower_id": (
        "Node parent_id should be smaller than its record_id.",
        "Record 1 have parent_id(2) greater than record_id(1)",
    ),
}


def adapt_cases(cases, additional_cases):
    """Interleave canonical and local cases without changing test execution order."""
    adapted = []
    for case in cases:
        position, name = CANONICAL_CASES[case["uuid"]]
        adapted.append(dict(case, position=position, test_name=name))

    combined = adapted + additional_cases
    positions = [case["position"] for case in combined]
    names = [case["test_name"] for case in combined]
    if len(set(positions)) != len(positions) or len(set(names)) != len(names):
        raise ValueError("Tree-building case positions and test names must be unique")

    result = []
    for case in sorted(combined, key=lambda case: case["position"]):
        if "error" in case["expected"]:
            message, comment = ERROR_DETAILS[case["test_name"]]
            case = dict(case, expected={"error": message}, error_comment=comment)
        # Preserve the original helper call syntax as well as its arguments.
        result.append(dict(case, keyword_assertions=case["position"] < 5))
    return result


def tree_assertions(node):
    """Walk expected data breadth-first, matching the original assertion order."""
    pending = deque([("root", node)])
    while pending:
        path, current = pending.popleft()
        children = current.get("children", [])
        # Canonical roots use id; child nodes use recordId.
        node_id = current["id"] if "id" in current else current["recordId"]
        yield path, node_id, len(children)
        pending.extend(
            (f"{path}.children[{index}]", child) for index, child in enumerate(children)
        )
