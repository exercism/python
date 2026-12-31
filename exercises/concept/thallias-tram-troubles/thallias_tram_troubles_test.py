import unittest

import pytest

from thallias_tram_troubles import (
    get_affected_stops,
    get_promotion_stops,
    get_return_route,
    get_station_signs,
    get_stop,
    get_stop_position,
)


def _result_message(call, actual_result, expected, requirement):
    return (
        f"Called {call}. "
        f"The function returned {actual_result!r}, but the tests "
        f"expected {expected!r} {requirement}"
    )


def _type_message(call, actual_result, expected_type):
    return (
        f"Called {call}. "
        f"The function returned {actual_result!r} with type "
        f"{type(actual_result).__name__}, but the tests expected "
        f"{expected_type.__name__}. "
        "Please return the type required by this task."
    )


def _mutation_message(call, route, original_route):
    return (
        f"Called {call}. "
        f"The input route changed from {original_route!r} to {route!r}. "
        "Please leave the input route unchanged."
    )


class ThalliasTramTroublesTest(unittest.TestCase):
    @pytest.mark.task(taskno=1)
    def test_find_first_stop_in_a_list(self):
        route = ["Depot", "Museum", "Market", "Harbor"]
        call = f"get_stop({route!r}, 0)"
        original_route = route[:]
        actual_result = get_stop(route, 0)
        expected = "Depot"
        error_msg = _result_message(
            call, actual_result, expected, "as the stop at the requested position."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_a_stop_in_a_tuple(self):
        route = ("Riverside", "Theater", "Hospital", "Gardens", "University", "Airport")
        call = f"get_stop({route!r}, 4)"
        actual_result = get_stop(route, 4)
        expected = "University"
        error_msg = _result_message(
            call, actual_result, expected, "as the stop at the requested position."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_last_stop_using_a_negative_position(self):
        call = "get_stop('DMRH', -1)"
        actual_result = get_stop("DMRH", -1)
        expected = "H"
        error_msg = _result_message(
            call, actual_result, expected, "as the stop at the requested position."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_a_stop_counting_back_from_the_end(self):
        route = (
            "Central",
            "Canal",
            "Library",
            "Gardens",
            "Stadium",
            "University",
            "Airport",
        )
        call = f"get_stop({route!r}, -3)"
        actual_result = get_stop(route, -3)
        expected = "Stadium"
        error_msg = _result_message(
            call, actual_result, expected, "as the stop at the requested position."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_stop_position_in_a_list_without_changing_it(self):
        route = ["Airport", "University", "Gardens", "Hospital", "Theater", "Riverside"]
        call = f"get_stop_position({route!r}, 'Hospital')"
        original_route = route[:]
        actual_result = get_stop_position(route, "Hospital")
        expected = 3
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "as the zero-based position of the requested stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = int
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_first_stop_position_in_a_tuple(self):
        route = ("Depot", "Museum", "Market", "Harbor")
        call = f"get_stop_position({route!r}, 'Depot')"
        actual_result = get_stop_position(route, "Depot")
        expected = 0
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "as the zero-based position of the requested stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = int
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=1)
    def test_find_last_station_code_position(self):
        call = "get_stop_position('CLGTSUA', 'A')"
        actual_result = get_stop_position("CLGTSUA", "A")
        expected = 6
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "as the zero-based position of the requested stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = int
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=2)
    def test_select_a_section_of_station_codes(self):
        call = "get_affected_stops('CLGTSUA', 2, 6)"
        actual_result = get_affected_stops("CLGTSUA", 2, 6)
        expected = "GTSU"
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the section including start and excluding stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = str
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=2)
    def test_select_a_tuple_section_using_negative_boundaries(self):
        route = (
            "Central",
            "Library",
            "Gardens",
            "Theater",
            "Stadium",
            "University",
            "Airport",
        )
        call = f"get_affected_stops({route!r}, -4, -1)"
        actual_result = get_affected_stops(route, -4, -1)
        expected = ("Theater", "Stadium", "University")
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the section including start and excluding stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = tuple
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=2)
    def test_select_a_list_section_without_changing_the_route(self):
        route = ["Depot", "Museum", "Market", "Harbor"]
        call = f"get_affected_stops({route!r}, 0, 2)"
        original_route = route[:]
        actual_result = get_affected_stops(route, 0, 2)
        expected = ["Depot", "Museum"]
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the section including start and excluding stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=2)
    def test_stop_boundary_can_extend_past_the_route(self):
        route = ["Depot", "Museum", "Market", "Harbor"]
        call = f"get_affected_stops({route!r}, 2, 10)"
        original_route = route[:]
        actual_result = get_affected_stops(route, 2, 10)
        expected = ["Market", "Harbor"]
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the section including start and excluding stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=2)
    def test_both_boundaries_can_extend_past_the_route(self):
        route = ("Depot", "Museum", "Market", "Harbor")
        call = f"get_affected_stops({route!r}, -10, 10)"
        actual_result = get_affected_stops(route, -10, 10)
        expected = route
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the section including start and excluding stop.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = tuple
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=2)
    def test_empty_sections_preserve_the_route_type(self):
        cases = (
            (["Depot", "Museum", "Market", "Harbor"], 2, 2, []),
            (("Depot", "Museum", "Market", "Harbor"), 8, 10, ()),
            ("DMRH", 3, 1, ""),
        )
        for variant, ((route, start, stop, expected)) in enumerate(cases, start=1):
            with self.subTest(
                f"variation #{variant}",
                route=route,
                start=start,
                stop=stop,
                expected=expected,
            ):
                call = f"get_affected_stops({route!r}, {start!r}, {stop!r})"
                original_route = route[:]
                actual_result = get_affected_stops(route, start, stop)
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the section including start and excluding stop.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=2)
    def test_empty_routes_preserve_the_route_type(self):
        for variant, route in enumerate(([], (), ""), start=1):
            with self.subTest(f"variation #{variant}", route=route, expected=route):
                call = f"get_affected_stops({route!r}, 0, 3)"
                original_route = route[:]
                actual_result = get_affected_stops(route, 0, 3)
                expected = original_route
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the section including start and excluding stop.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=3)
    def test_promotion_on_an_odd_length_route_without_changing_it(self):
        route = [
            "Central",
            "Canal",
            "Library",
            "Gardens",
            "Stadium",
            "University",
            "Airport",
        ]
        call = f"get_promotion_stops({route!r})"
        original_route = route[:]
        actual_result = get_promotion_stops(route)
        expected = ["Central", "Library", "Stadium", "Airport"]
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the first stop and every other stop afterward.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=3)
    def test_promotion_on_an_even_length_tuple_route(self):
        route = ("Seafront", "Marina", "Aquarium", "Theater", "Gardens", "Central")
        call = f"get_promotion_stops({route!r})"
        actual_result = get_promotion_stops(route)
        expected = ("Seafront", "Aquarium", "Gardens")
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the first stop and every other stop afterward.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = tuple
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=3)
    def test_promotion_on_a_string_of_station_codes(self):
        call = "get_promotion_stops('DMRH')"
        actual_result = get_promotion_stops("DMRH")
        expected = "DR"
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the first stop and every other stop afterward.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = str
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=3)
    def test_promotion_on_empty_routes(self):
        for variant, route in enumerate(([], (), ""), start=1):
            with self.subTest(f"variation #{variant}", route=route, expected=route):
                call = f"get_promotion_stops({route!r})"
                original_route = route[:]
                actual_result = get_promotion_stops(route)
                expected = original_route
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the first stop and every other stop afterward.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=3)
    def test_promotion_includes_the_only_stop(self):
        for variant, route in enumerate((["Depot"], ("Depot",), "D"), start=1):
            with self.subTest(f"variation #{variant}", route=route, expected=route):
                call = f"get_promotion_stops({route!r})"
                original_route = route[:]
                actual_result = get_promotion_stops(route)
                expected = original_route
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the first stop and every other stop afterward.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=4)
    def test_return_route_reverses_a_list_without_changing_it(self):
        route = ["Northgate", "Library", "Market", "Theater", "Canal", "Southgate"]
        call = f"get_return_route({route!r})"
        original_route = route[:]
        actual_result = get_return_route(route)
        expected = ["Southgate", "Canal", "Theater", "Market", "Library", "Northgate"]
        error_msg = _result_message(
            call, actual_result, expected, "for the complete journey in reverse order."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
        mutation_error_msg = _mutation_message(call, route, original_route)
        self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=4)
    def test_return_route_reverses_an_odd_length_tuple(self):
        route = (
            "Central",
            "Canal",
            "Library",
            "Gardens",
            "Stadium",
            "University",
            "Airport",
        )
        call = f"get_return_route({route!r})"
        actual_result = get_return_route(route)
        expected = (
            "Airport",
            "University",
            "Stadium",
            "Gardens",
            "Library",
            "Canal",
            "Central",
        )
        error_msg = _result_message(
            call, actual_result, expected, "for the complete journey in reverse order."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = tuple
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=4)
    def test_return_route_reverses_station_codes(self):
        call = "get_return_route('DMRH')"
        actual_result = get_return_route("DMRH")
        expected = "HRMD"
        error_msg = _result_message(
            call, actual_result, expected, "for the complete journey in reverse order."
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = str
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=4)
    def test_return_route_preserves_empty_route_types(self):
        for variant, route in enumerate(([], (), ""), start=1):
            with self.subTest(f"variation #{variant}", route=route, expected=route):
                call = f"get_return_route({route!r})"
                original_route = route[:]
                actual_result = get_return_route(route)
                expected = original_route
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the complete journey in reverse order.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=4)
    def test_return_route_preserves_a_single_stop(self):
        for variant, route in enumerate((["Depot"], ("Depot",), "D"), start=1):
            with self.subTest(f"variation #{variant}", route=route, expected=route):
                call = f"get_return_route({route!r})"
                original_route = route[:]
                actual_result = get_return_route(route)
                expected = original_route
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the complete journey in reverse order.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = type(route)
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
                mutation_error_msg = _mutation_message(call, route, original_route)
                self.assertEqual(route, original_route, msg=mutation_error_msg)

    @pytest.mark.task(taskno=5)
    def test_signs_follow_the_transmitted_station_order(self):
        transmission = bytes([4, 2, 0, 3, 1])
        call = f"get_station_signs({transmission!r})"
        actual_result = get_station_signs(transmission)
        expected = ["P: Park", "R: Market", "D: Depot", "H: Harbor", "M: Museum"]
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the transmitted station IDs in order, including repeats.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=5)
    def test_signs_preserve_repeated_station_ids(self):
        transmission = bytes([4, 2, 4, 0, 1, 3, 0])
        call = f"get_station_signs({transmission!r})"
        actual_result = get_station_signs(transmission)
        expected = [
            "P: Park",
            "R: Market",
            "P: Park",
            "D: Depot",
            "M: Museum",
            "H: Harbor",
            "D: Depot",
        ]
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the transmitted station IDs in order, including repeats.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=5)
    def test_an_empty_transmission_produces_no_signs(self):
        call = "get_station_signs(b'')"
        actual_result = get_station_signs(b"")
        expected = []
        error_msg = _result_message(
            call,
            actual_result,
            expected,
            "for the transmitted station IDs in order, including repeats.",
        )
        self.assertEqual(actual_result, expected, msg=error_msg)
        expected_type = list
        type_error_msg = _type_message(call, actual_result, expected_type)
        self.assertIs(type(actual_result), expected_type, msg=type_error_msg)

    @pytest.mark.task(taskno=5)
    def test_individual_station_ids_select_their_signs(self):
        cases = (
            (bytes([0]), ["D: Depot"]),
            (bytes([1]), ["M: Museum"]),
            (bytes([2]), ["R: Market"]),
            (bytes([3]), ["H: Harbor"]),
            (bytes([4]), ["P: Park"]),
        )
        for variant, (transmission, expected) in enumerate(cases, start=1):
            with self.subTest(
                f"variation #{variant}", transmission=transmission, expected=expected
            ):
                call = f"get_station_signs({transmission!r})"
                actual_result = get_station_signs(transmission)
                error_msg = _result_message(
                    call,
                    actual_result,
                    expected,
                    "for the transmitted station IDs in order, including repeats.",
                )
                self.assertEqual(actual_result, expected, msg=error_msg)
                expected_type = list
                type_error_msg = _type_message(call, actual_result, expected_type)
                self.assertIs(type(actual_result), expected_type, msg=type_error_msg)
