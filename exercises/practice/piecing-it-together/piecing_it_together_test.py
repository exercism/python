# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/piecing-it-together/canonical-data.json
# File last updated on 2026-12-29

import unittest

from piecing_it_together import (
    jigsaw_data,
)


class PiecingItTogetherTest(unittest.TestCase):
    def test_1000_pieces_puzzle_with_1_6_aspect_ratio(self):
        result = jigsaw_data({"pieces": 1000, "aspect_ratio": 1.6})
        expected = {
            "pieces": 1000,
            "border": 126,
            "inside": 874,
            "rows": 25,
            "columns": 40,
            "aspect_ratio": 1.6,
            "format": "landscape",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_square_puzzle_with_32_rows(self):
        result = jigsaw_data({"rows": 32, "format": "square"})
        expected = {
            "pieces": 1024,
            "border": 124,
            "inside": 900,
            "rows": 32,
            "columns": 32,
            "aspect_ratio": 1.0,
            "format": "square",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_400_pieces_square_puzzle_with_only_inside_pieces_and_aspect_ratio(self):
        result = jigsaw_data({"inside": 324, "aspect_ratio": 1.0})
        expected = {
            "pieces": 400,
            "border": 76,
            "inside": 324,
            "rows": 20,
            "columns": 20,
            "aspect_ratio": 1.0,
            "format": "square",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_1500_pieces_landscape_puzzle_with_30_rows_and_5_3_aspect_ratio(self):
        result = jigsaw_data({"rows": 30, "aspect_ratio": 1.6666666666666667})
        expected = {
            "pieces": 1500,
            "border": 156,
            "inside": 1344,
            "rows": 30,
            "columns": 50,
            "aspect_ratio": 1.6666666666666667,
            "format": "landscape",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_300_pieces_portrait_puzzle_with_70_border_pieces(self):
        result = jigsaw_data({"pieces": 300, "border": 70, "format": "portrait"})
        expected = {
            "pieces": 300,
            "border": 70,
            "inside": 230,
            "rows": 25,
            "columns": 12,
            "aspect_ratio": 0.48,
            "format": "portrait",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_puzzle_with_insufficient_data(self):
        with self.assertRaises(ValueError) as err:
            jigsaw_data({"pieces": 1500, "format": "landscape"})
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "Insufficient data")

    def test_puzzle_with_contradictory_data(self):
        with self.assertRaises(ValueError) as err:
            jigsaw_data({"rows": 100, "columns": 1000, "format": "square"})
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "Contradictory data")

    # Additional tests for this track

    def test_puzzle_with_rows_and_columns_supplied(self):
        result = jigsaw_data({"rows": 3, "columns": 4})
        expected = {
            "pieces": 12,
            "border": 10,
            "inside": 2,
            "rows": 3,
            "columns": 4,
            "aspect_ratio": 1.3333333333333333,
            "format": "landscape",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_two_row_puzzle_with_no_inside_pieces(self):
        result = jigsaw_data({"rows": 2, "columns": 5})
        expected = {
            "pieces": 10,
            "border": 10,
            "inside": 0,
            "rows": 2,
            "columns": 5,
            "aspect_ratio": 2.5,
            "format": "landscape",
        }
        self.assertEqual(result.keys(), expected.keys())
        for field, value in expected.items():
            if field == "aspect_ratio":
                self.assertAlmostEqual(result[field], value, delta=1e-7)
            else:
                self.assertEqual(result[field], value, field)

    def test_puzzle_with_contradictory_piece_count(self):
        with self.assertRaises(ValueError) as err:
            jigsaw_data({"rows": 3, "columns": 4, "pieces": 13})
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "Contradictory data")

    def test_puzzle_with_ambiguous_orientation(self):
        with self.assertRaises(ValueError) as err:
            jigsaw_data({"pieces": 300, "border": 70})
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "Insufficient data")
