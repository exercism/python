# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/flatten-array/canonical-data.json
# File last updated on 2026-12-25

import unittest

from flatten_array import (
    flatten,
)


class FlattenArrayTest(unittest.TestCase):

    def test_empty(self):
        self.assertEqual(flatten([]), [])

    def test_no_nesting(self):
        self.assertEqual(flatten([0, 1, 2]), [0, 1, 2])

    def test_flattens_a_nested_array(self):
        self.assertEqual(flatten([[[]]]), [])

    def test_flattens_array_with_just_integers_present(self):
        self.assertEqual(flatten([1, [2, 3, 4, 5, 6, 7], 8]), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_5_level_nesting(self):
        self.assertEqual(
            flatten([0, 2, [[2, 3], 8, 100, 4, [[[50]]]], -2]),
            [0, 2, 2, 3, 8, 100, 4, 50, -2],
        )

    def test_5_level_nesting_with_multiple_nested_arrays(self):
        self.assertEqual(
            flatten([1, [2, [[3]], [4, [[5]]], 6, 7], 8]), [1, 2, 3, 4, 5, 6, 7, 8]
        )

    def test_null_values_are_omitted_from_the_final_result(self):
        self.assertEqual(flatten([1, 2, None]), [1, 2])

    def test_consecutive_null_values_at_the_front_of_the_array_are_omitted_from_the_final_result(
        self,
    ):
        self.assertEqual(flatten([None, None, 3]), [3])

    def test_consecutive_null_values_in_the_middle_of_the_array_are_omitted_from_the_final_result(
        self,
    ):
        self.assertEqual(flatten([1, None, None, 4]), [1, 4])

    def test_4_level_nested_array_with_null_values(self):
        self.assertEqual(
            flatten([0, 2, [[2, 3], 8, [[100]], None, [[None]]], -2]),
            [0, 2, 2, 3, 8, 100, -2],
        )

    def test_all_values_in_nested_array_are_null(self):
        self.assertEqual(
            flatten([None, [[[None]]], None, None, [[None, None], None], None]), []
        )
