"""Behavioral checks for the Awkward Ice-Cream Stand."""

from copy import deepcopy
import unittest
from unittest.mock import patch
import pytest
import walrus_operator as stand
from stand_support import OrderSource, estimate_production_cost
from flavor_data import (
    AVAILABLE_INGREDIENTS,
    RECIPES,
    LABEL_CASES,
    STOCK_CASES,
    SHORTLIST_CASES,
    SUPPLIER_CASES,
    ORDER_CASES,
)


def _result_message(call, actual_result, expected, requirement, contains=False):
    expected_description = (
        f"a result containing {expected!r}" if contains else repr(expected)
    )
    return f"We called {call} and got {actual_result!r}, but the tests expected {expected_description}. {requirement}"


class AwkwardIceCreamStandTest(unittest.TestCase):

    @pytest.mark.task(taskno=1)
    def test_clean_labels_and_keep_first_seen_order(self):
        given = [
            "~~ brown crunch...",
            "--GOAT COOKIE;;",
            "goat cookie",
            "... ; ~~",
            "lemon-oreo",
            "brown  crunch",
        ]
        original = given[:]
        expected_result = ["Brown Crunch", "Goat Cookie", "Lemon-Oreo", "Brown  Crunch"]
        error_msg = "Please trim the specified edge characters, title-case names, and keep each nonempty label once in first-seen order."

        call = f"prepare_flavor_labels({given!r})"
        actual = stand.prepare_flavor_labels(given)

        self.assertIsInstance(
            actual,
            list,
            msg="Please return the cleaned labels as a list in first-seen order.",
        )
        failure_msg = _result_message(call, actual, expected_result, error_msg)
        self.assertEqual(actual, expected_result, msg=failure_msg)

        self.assertEqual(given, original, msg=error_msg)

    @pytest.mark.task(taskno=1)
    def test_empty_suggestions_return_an_empty_list(self):
        given = []
        expected_result = []
        error_msg = "Please trim the specified edge characters, title-case names, and keep each nonempty label once in first-seen order."

        call = f"prepare_flavor_labels({given!r})"
        actual_result = stand.prepare_flavor_labels(given)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=1)
    def test_discard_suggestions_that_clean_to_empty_labels(self):
        given = ["", " ~-.;"]
        expected_result = []
        error_msg = "Please trim the specified edge characters, title-case names, and keep each nonempty label once in first-seen order."

        call = f"prepare_flavor_labels({given!r})"
        actual_result = stand.prepare_flavor_labels(given)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=1)
    def test_varied_label_inputs(self):
        error_msg = "Please preserve first-seen order after cleanup and deduplication, without changing the original suggestions."
        for variant, (given, expected) in enumerate(LABEL_CASES, start=1):
            with self.subTest(f"variation #{variant}", suggestions=given):
                original = given[:]
                call = f"prepare_flavor_labels({given!r})"
                actual = stand.prepare_flavor_labels(given)
                self.assertIsInstance(
                    actual,
                    list,
                    msg="Please return the cleaned labels as a list in first-seen order.",
                )
                expected_result = expected
                failure_msg = _result_message(call, actual, expected_result, error_msg)
                self.assertEqual(actual, expected_result, msg=failure_msg)
                self.assertEqual(given, original, msg=error_msg)

    @pytest.mark.task(taskno=2)
    def test_inventory_seven_flavors(self):
        error_msg = "Please separate ready flavors from those missing ingredients, and leave the supplied recipes and stock unchanged."
        recipes, stock = (deepcopy(RECIPES), AVAILABLE_INGREDIENTS.copy())
        call = f"check_ingredient_stock({recipes!r}, {stock!r})"
        actual_result = stand.check_ingredient_stock(recipes, stock)
        expected_result = {
            "ready": [
                "Brown Crunch",
                "Silence Cherry",
                "Pumpkin Trash Break",
                "Strawberry Cream Disease",
                "Cherry Chai",
            ],
            "missing": {"Mango Cats": {"cats"}, "Goat Cookie": {"goats"}},
        }
        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)
        self.assertEqual(recipes, RECIPES, msg=error_msg)
        self.assertEqual(stock, AVAILABLE_INGREDIENTS, msg=error_msg)

    @pytest.mark.task(taskno=2)
    def test_inventory_boundaries(self):
        error_msg = "Please treat every ingredient name as required, even if its cost is zero. An empty recipe has no missing ingredients."
        call = "check_ingredient_stock([], set())"
        actual_result = stand.check_ingredient_stock([], set())
        expected_result = {"ready": [], "missing": {}}
        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)
        recipes = [
            {"name": "Empty", "ingredients": {}, "preparation_cost": 0},
            {
                "name": "Missing",
                "ingredients": {"cats": 0, "mangoes": 2},
                "preparation_cost": 0,
            },
        ]
        call = f"check_ingredient_stock({recipes!r}, set())"
        actual_result = stand.check_ingredient_stock(recipes, set())
        expected_result = {
            "ready": ["Empty"],
            "missing": {"Missing": {"cats", "mangoes"}},
        }
        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=2)
    def test_varied_stock_inputs(self):
        error_msg = "Please report all missing ingredient names for each blocked flavor, preserving the order of ready flavors and leaving inputs unchanged."
        for variant, (recipes, stock, expected) in enumerate(STOCK_CASES, start=1):
            with self.subTest(f"variation #{variant}", recipe_count=len(recipes)):
                original = deepcopy((recipes, stock))
                call = f"check_ingredient_stock({recipes!r}, {stock!r})"
                actual_result = stand.check_ingredient_stock(recipes, stock)
                expected_result = expected
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
                self.assertEqual((recipes, stock), original, msg=error_msg)

    @pytest.mark.task(taskno=3)
    def test_seven_costs_and_shortlist(self):
        error_msg = "Please keep affordable proposals in input order, calculate each cost once, and return the remaining per-recipe allowance."
        recipes = deepcopy(RECIPES)
        self.assertEqual(
            [estimate_production_cost(recipe) for recipe in recipes],
            [3, 12, 10, 18, 1, 0, 7],
            msg=error_msg,
        )
        with patch("stand_support.sum", wraps=sum, create=True) as estimate:
            call = f"create_tasting_shortlist({recipes!r}, 10)"
            result = stand.create_tasting_shortlist(recipes, 10)
        expected_result = [
            ("Brown Crunch", 7),
            ("Pumpkin Trash Break", 0),
            ("Strawberry Cream Disease", 9),
            ("Goat Cookie", 10),
            ("Cherry Chai", 3),
        ]
        failure_msg = _result_message(call, result, expected_result, error_msg)
        self.assertEqual(result, expected_result, msg=failure_msg)
        self.assertEqual(
            estimate.call_count,
            len(recipes),
            msg="Please calculate each recipe cost once, using the supplied helper.",
        )
        self.assertEqual(recipes, RECIPES, msg=error_msg)

    @pytest.mark.task(taskno=3)
    def test_zero_budget_retains_repeated_free_proposals(self):
        free = RECIPES[5]
        recipes = [free, RECIPES[0], free]
        expected_result = [("Goat Cookie", 0), ("Goat Cookie", 0)]
        error_msg = "Please accept zero and exact-limit costs, retain repeated proposals, and return an empty list for empty input."

        call = f"create_tasting_shortlist({recipes!r}, 0)"
        actual_result = stand.create_tasting_shortlist(recipes, 0)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=3)
    def test_empty_shortlist_does_not_calculate_costs(self):
        recipes = []
        expected_result = []
        error_msg = "Please accept zero and exact-limit costs, retain repeated proposals, and return an empty list for empty input."
        call = f"create_tasting_shortlist({recipes!r}, 10)"

        with patch("stand_support.sum", wraps=sum, create=True) as estimate:
            actual_result = stand.create_tasting_shortlist(recipes, 10)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

        estimate.assert_not_called()

    @pytest.mark.task(taskno=3)
    def test_varied_shortlist_inputs(self):
        error_msg = "Please apply the supplied limit independently to every recipe and retain each affordable proposal in input order."
        for variant, (recipes, limit, expected) in enumerate(SHORTLIST_CASES, start=1):
            with self.subTest(
                f"variation #{variant}", recipe_count=len(recipes), spending_limit=limit
            ):
                original = deepcopy(recipes)
                with patch("stand_support.sum", wraps=sum, create=True) as estimate:
                    call = f"create_tasting_shortlist({recipes!r}, {limit!r})"
                    actual_result = stand.create_tasting_shortlist(recipes, limit)
                    expected_result = expected
                    failure_msg = _result_message(
                        call, actual_result, expected_result, error_msg
                    )
                    self.assertEqual(actual_result, expected_result, msg=failure_msg)
                self.assertEqual(estimate.call_count, len(recipes), msg=error_msg)
                self.assertEqual(recipes, original, msg=error_msg)

    @pytest.mark.task(taskno=3)
    def test_notes_do_not_affect_decisions(self):
        error_msg = "Please treat recipe notes as descriptive context. Decisions depend on the ingredient stock, calculated cost, and supplied budget."
        recipes = deepcopy(RECIPES)
        without_notes = deepcopy(RECIPES)
        for recipe in without_notes:
            recipe.pop("note", None)
        with_other_notes = deepcopy(RECIPES)
        for recipe in with_other_notes:
            recipe["note"] = "Too expensive? That depends entirely on the budget."
        for variant, given in enumerate((without_notes, with_other_notes), start=1):
            with self.subTest(f"variation #{variant}"):
                call = f"check_ingredient_stock({given!r}, {AVAILABLE_INGREDIENTS!r})"
                actual_result = stand.check_ingredient_stock(
                    given, AVAILABLE_INGREDIENTS
                )
                expected_result = stand.check_ingredient_stock(
                    recipes, AVAILABLE_INGREDIENTS
                )
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
                call = f"create_tasting_shortlist({given!r}, 10)"
                actual_result = stand.create_tasting_shortlist(given, 10)
                expected_result = stand.create_tasting_shortlist(recipes, 10)
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
                call = f"create_tasting_shortlist({given!r}, 20)"
                actual_result = stand.create_tasting_shortlist(given, 20)
                expected_result = stand.create_tasting_shortlist(recipes, 20)
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
        call = f"create_tasting_shortlist({recipes!r}, 20)"
        actual_result = stand.create_tasting_shortlist(recipes, 20)
        expected_result = ("Silence Cherry", 8)
        failure_msg = _result_message(
            call, actual_result, expected_result, error_msg, contains=True
        )
        self.assertIn(expected_result, actual_result, msg=failure_msg)

    @pytest.mark.task(taskno=4)
    def test_find_first_available_supplier_in_preference_order(self):
        suppliers = [
            {"name": "Missing", "prices": {}},
            {"name": "Unavailable", "prices": {"cats": None}},
            {"name": "Preferred", "prices": {"cats": 7}},
            {"name": "Cheap", "prices": {"cats": 0}},
        ]
        original = deepcopy(suppliers)
        expected_result = ("Preferred", 7)
        error_msg = "Please return the first available supplier and quote. Zero is a valid quote; a missing key or None means unavailable."

        call = f"find_supplier('cats', {suppliers!r})"
        actual_result = stand.find_supplier("cats", suppliers)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

        self.assertEqual(suppliers, original, msg=error_msg)

    @pytest.mark.task(taskno=4)
    def test_accept_zero_supplier_quote(self):
        suppliers = [{"name": "Cheap", "prices": {"cats": 0}}]
        original = deepcopy(suppliers)
        expected_result = ("Cheap", 0)
        error_msg = "Please return the first available supplier and quote. Zero is a valid quote; a missing key or None means unavailable."

        call = f"find_supplier('cats', {suppliers!r})"
        actual_result = stand.find_supplier("cats", suppliers)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

        self.assertEqual(suppliers, original, msg=error_msg)

    @pytest.mark.task(taskno=4)
    def test_missing_ingredient_has_no_supplier_quote(self):
        suppliers = [
            {"name": "Local Dairy", "prices": {"cream": 2}},
            {"name": "Out Of Stock", "prices": {"goats": None}},
        ]
        original = deepcopy(suppliers)
        error_msg = "Please return the first available supplier and quote. Zero is a valid quote; a missing key or None means unavailable."

        call = f"find_supplier('goats', {suppliers!r})"
        actual_result = stand.find_supplier("goats", suppliers)

        failure_msg = _result_message(call, actual_result, None, error_msg)
        self.assertIsNone(actual_result, msg=failure_msg)

        self.assertEqual(suppliers, original, msg=error_msg)

    @pytest.mark.task(taskno=4)
    def test_empty_supplier_list_has_no_quote(self):
        suppliers = []
        error_msg = "Please return the first available supplier and quote. Zero is a valid quote; a missing key or None means unavailable."

        call = f"find_supplier('cats', {suppliers!r})"
        actual_result = stand.find_supplier("cats", suppliers)

        failure_msg = _result_message(call, actual_result, None, error_msg)
        self.assertIsNone(actual_result, msg=failure_msg)

    @pytest.mark.task(taskno=4)
    def test_supplier_stops_searching_after_success(self):
        error_msg = "Please stop searching suppliers after the first available quote, including a zero quote."

        class UnvisitedPrices(dict):

            def get(self, key, default=None):
                raise AssertionError("The search continued after finding a quote.")

        suppliers = [
            {"name": "First", "prices": {"cats": 0}},
            {"name": "Later", "prices": UnvisitedPrices()},
        ]
        expected_result = ("First", 0)

        call = f"find_supplier('cats', {suppliers!r})"
        actual_result = stand.find_supplier("cats", suppliers)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=4)
    def test_varied_supplier_inputs(self):
        error_msg = "Please follow supplier preference order, not price order, and accept a quote of zero."
        for variant, (ingredient, suppliers, expected) in enumerate(
            SUPPLIER_CASES, start=1
        ):
            with self.subTest(f"variation #{variant}", ingredient=ingredient):
                original = deepcopy(suppliers)
                expected_result = expected

                call = f"find_supplier({ingredient!r}, {suppliers!r})"
                actual_result = stand.find_supplier(ingredient, suppliers)

                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)

                self.assertEqual(suppliers, original, msg=error_msg)

    @pytest.mark.task(taskno=5)
    def test_preparation_tally(self):
        error_msg = "Please read each order once, skip cancelled orders, and add scoops for repeated active flavors without changing the orders."
        orders = [
            {"flavor": "Brown Crunch", "scoops": 2, "cancelled": False},
            {"flavor": "Mango Cats", "scoops": 9, "cancelled": True},
            {"flavor": "Goat Cookie", "scoops": 1, "cancelled": False},
            {"flavor": "Brown Crunch", "scoops": 3, "cancelled": False},
        ]
        original = deepcopy(orders)

        class CountingSource(OrderSource):
            reads = 0

            def next_order(self):
                self.reads += 1
                return super().next_order()

        source = CountingSource(orders)
        call = f"build_preparation_queue(source with original orders {original!r})"
        actual_result = stand.build_preparation_queue(source)
        expected_result = {"Brown Crunch": 5, "Goat Cookie": 1}
        failure_msg = _result_message(call, actual_result, expected_result, error_msg)

        self.assertEqual(actual_result, expected_result, msg=failure_msg)
        self.assertEqual(source.reads, len(orders) + 1, msg=error_msg)
        self.assertEqual(orders, original, msg=error_msg)
        self.assertIsNone(source.next_order(), msg=error_msg)

    @pytest.mark.task(taskno=5)
    def test_empty_source_returns_empty_preparation_queue(self):
        orders = []
        expected_result = {}
        error_msg = (
            "Please return an empty preparation tally when there are no active orders."
        )

        call = f"build_preparation_queue(OrderSource({orders!r}))"
        source = OrderSource(orders)
        actual_result = stand.build_preparation_queue(source)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=5)
    def test_cancelled_orders_return_empty_preparation_queue(self):
        orders = [{"flavor": "Mango Cats", "scoops": 3, "cancelled": True}]
        expected_result = {}
        error_msg = (
            "Please return an empty preparation tally when there are no active orders."
        )

        call = f"build_preparation_queue(OrderSource({orders!r}))"
        source = OrderSource(orders)
        actual_result = stand.build_preparation_queue(source)

        failure_msg = _result_message(call, actual_result, expected_result, error_msg)
        self.assertEqual(actual_result, expected_result, msg=failure_msg)

    @pytest.mark.task(taskno=5)
    def test_varied_order_inputs(self):
        error_msg = "Please combine all active orders until exhaustion, including orders after cancellations, and leave their records unchanged."
        for variant, (orders, expected) in enumerate(ORDER_CASES, start=1):
            with self.subTest(f"variation #{variant}", order_count=len(orders)):
                original = deepcopy(orders)
                source = OrderSource(orders)
                call = (
                    f"build_preparation_queue(source with original orders {original!r})"
                )
                actual_result = stand.build_preparation_queue(source)
                expected_result = expected
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
                call = f"build_preparation_queue(the same source after the preceding call, with original orders {original!r})"
                actual_result = stand.build_preparation_queue(source)
                expected_result = {}
                failure_msg = _result_message(
                    call, actual_result, expected_result, error_msg
                )
                self.assertEqual(actual_result, expected_result, msg=failure_msg)
                self.assertEqual(orders, original, msg=error_msg)
