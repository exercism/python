# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/baffling-birthdays/canonical-data.json
# File last updated on 2026-12-24


import random
from datetime import datetime
from calendar import isleap
import unittest

from baffling_birthdays import (
    estimated_probability_of_shared_birthday,
    random_birthdates,
    shared_birthday,
)


class BafflingBirthdaysTest(unittest.TestCase):
    def test_one_birthdate(self):
        self.assertEqual(shared_birthday(["2000-01-01"]), False)

    def test_two_birthdates_with_same_year_month_and_day(self):
        self.assertEqual(shared_birthday(["2000-01-01", "2000-01-01"]), True)

    def test_two_birthdates_with_same_year_and_month_but_different_day(self):
        self.assertEqual(shared_birthday(["2012-05-09", "2012-05-17"]), False)

    def test_two_birthdates_with_same_month_and_day_but_different_year(self):
        self.assertEqual(shared_birthday(["1999-10-23", "1988-10-23"]), True)

    def test_two_birthdates_with_same_year_but_different_month_and_day(self):
        self.assertEqual(shared_birthday(["2007-12-19", "2007-04-27"]), False)

    def test_two_birthdates_with_different_year_month_and_day(self):
        self.assertEqual(shared_birthday(["1997-08-04", "1963-11-23"]), False)

    def test_multiple_birthdates_without_shared_birthday(self):
        self.assertEqual(
            shared_birthday(["1966-07-29", "1977-02-12", "2001-12-25", "1980-11-10"]),
            False,
        )

    def test_multiple_birthdates_with_one_shared_birthday(self):
        self.assertEqual(
            shared_birthday(["1966-07-29", "1977-02-12", "2001-07-29", "1980-11-10"]),
            True,
        )

    def test_multiple_birthdates_with_more_than_one_shared_birthday(self):
        self.assertEqual(
            shared_birthday(
                ["1966-07-29", "1977-02-12", "2001-12-25", "1980-07-29", "2019-02-12"]
            ),
            True,
        )

    def test_for_one_person(self):
        self.assertAlmostEqual(
            estimated_probability_of_shared_birthday(1), 0.0, delta=2
        )

    def test_among_ten_people(self):
        self.assertAlmostEqual(
            estimated_probability_of_shared_birthday(10), 11.694818, delta=2
        )

    def test_among_twenty_three_people(self):
        self.assertAlmostEqual(
            estimated_probability_of_shared_birthday(23), 50.729723, delta=2
        )

    def test_among_seventy_people(self):
        self.assertAlmostEqual(
            estimated_probability_of_shared_birthday(70), 99.915958, delta=2
        )

    def test_generate_requested_number_of_birthdates(self):
        groups = [1, 2, 5, 8, 10, 20, 23, 34]
        for variant, number in enumerate(groups, 1):
            with self.subTest(f"variation #{variant}", number=number):
                actual_result = random_birthdates(number)
                self.assertEqual(len(actual_result), number)

    def test_years_are_not_leap_years(self):
        has_leap_year = any(isleap(date.year) for date in random_birthdates(200))
        self.assertFalse(
            has_leap_year, msg="The list unexpectedly contains a leap year."
        )

    def test_random_birthdates_random_months(self):
        state = random.getstate()
        try:
            random.seed(42)
            birthday_months = {date.month for date in random_birthdates(200)}
            self.assertEqual(
                len(birthday_months),
                12,
                msg="There are less than 12 months represented.",
            )
        finally:
            random.setstate(state)

    def test_random_birthdates_random_days(self):
        state = random.getstate()
        try:
            random.seed(42)
            birthdays = {date.day for date in random_birthdates(250)}
            self.assertGreaterEqual(
                len(birthdays), 30, msg="There should be at least 30 days represented."
            )
        finally:
            random.setstate(state)
