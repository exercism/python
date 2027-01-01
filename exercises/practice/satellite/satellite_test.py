# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/satellite/canonical-data.json
# File last updated on 2027-01-01

import unittest

from satellite import (
    tree_from_traversals,
)


class SatelliteTest(unittest.TestCase):

    def test_empty_tree(self):
        self.assertEqual(tree_from_traversals([], []), {})

    def test_tree_with_one_item(self):
        self.assertEqual(
            tree_from_traversals(["a"], ["a"]), {"v": "a", "l": {}, "r": {}}
        )

    def test_tree_with_many_items(self):
        self.assertEqual(
            tree_from_traversals(["a", "i", "x", "f", "r"], ["i", "a", "f", "x", "r"]),
            {
                "v": "a",
                "l": {"v": "i", "l": {}, "r": {}},
                "r": {
                    "v": "x",
                    "l": {"v": "f", "l": {}, "r": {}},
                    "r": {"v": "r", "l": {}, "r": {}},
                },
            },
        )

    def test_reject_traversals_of_different_length(self):
        with self.assertRaises(ValueError) as err:
            tree_from_traversals(["a", "b"], ["b", "a", "r"])
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "traversals must have the same length")

    def test_reject_inconsistent_traversals_of_same_length(self):
        with self.assertRaises(ValueError) as err:
            tree_from_traversals(["x", "y", "z"], ["a", "b", "c"])
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(
            err.exception.args[0], "traversals must have the same elements"
        )

    def test_reject_traversals_with_repeated_items(self):
        with self.assertRaises(ValueError) as err:
            tree_from_traversals(["a", "b", "a"], ["b", "a", "a"])
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "traversals must contain unique items")

    def test_a_degenerate_binary_tree(self):
        self.assertEqual(
            tree_from_traversals(["a", "b", "c", "d"], ["d", "c", "b", "a"]),
            {
                "v": "a",
                "l": {
                    "v": "b",
                    "l": {"v": "c", "l": {"v": "d", "l": {}, "r": {}}, "r": {}},
                    "r": {},
                },
                "r": {},
            },
        )

    def test_another_degenerate_binary_tree(self):
        self.assertEqual(
            tree_from_traversals(["a", "b", "c", "d"], ["a", "b", "c", "d"]),
            {
                "v": "a",
                "l": {},
                "r": {
                    "v": "b",
                    "l": {},
                    "r": {"v": "c", "l": {}, "r": {"v": "d", "l": {}, "r": {}}},
                },
            },
        )

    def test_tree_with_many_more_items(self):
        self.assertEqual(
            tree_from_traversals(
                ["a", "b", "d", "g", "h", "c", "e", "f", "i"],
                ["g", "d", "h", "b", "a", "e", "c", "i", "f"],
            ),
            {
                "v": "a",
                "l": {
                    "v": "b",
                    "l": {
                        "v": "d",
                        "l": {"v": "g", "l": {}, "r": {}},
                        "r": {"v": "h", "l": {}, "r": {}},
                    },
                    "r": {},
                },
                "r": {
                    "v": "c",
                    "l": {"v": "e", "l": {}, "r": {}},
                    "r": {"v": "f", "l": {"v": "i", "l": {}, "r": {}}, "r": {}},
                },
            },
        )
