# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/eliuds-eggs/canonical-data.json
# File last updated on 2026-12-25

import unittest

from eliuds_eggs import (
    egg_count,
)


class EliudsEggsTest(unittest.TestCase):

    def test_0_eggs(self):
        self.assertEqual(egg_count(0), 0)

    def test_1_egg(self):
        self.assertEqual(egg_count(16), 1)

    def test_4_eggs(self):
        self.assertEqual(egg_count(89), 4)

    def test_13_eggs(self):
        self.assertEqual(egg_count(2000000000), 13)
