# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/split-second-stopwatch/canonical-data.json
# File last updated on 2026-12-21


import unittest

from split_second_stopwatch import (
    Stopwatch,
)
from unittest.mock import Mock


class SplitSecondStopwatchTest(unittest.TestCase):
    def setUp(self):
        # The clock returns seconds from an arbitrary starting point.
        self.clock = Mock(return_value=1000.0)
        self.stopwatch = Stopwatch(clock=self.clock)

    def advance_time(self, duration):
        hours, minutes, seconds = map(int, duration.split(":"))
        self.clock.return_value += hours * 3600 + minutes * 60 + seconds

    def test_new_stopwatch_starts_in_ready_state(self):
        self.assertEqual(self.stopwatch.state, "ready")

    def test_new_stopwatch_s_current_lap_has_no_elapsed_time(self):
        self.assertEqual(self.stopwatch.current_lap, "00:00:00")

    def test_new_stopwatch_s_total_has_no_elapsed_time(self):
        self.assertEqual(self.stopwatch.total, "00:00:00")

    def test_new_stopwatch_does_not_have_previous_laps(self):
        self.assertEqual(self.stopwatch.previous_laps, [])

    def test_start_from_ready_state_changes_state_to_running(self):
        self.stopwatch.start()
        self.assertEqual(self.stopwatch.state, "running")

    def test_start_does_not_change_previous_laps(self):
        self.stopwatch.start()
        self.assertEqual(self.stopwatch.previous_laps, [])

    def test_start_initiates_time_tracking_for_current_lap(self):
        self.stopwatch.start()
        self.advance_time("00:00:05")
        self.assertEqual(self.stopwatch.current_lap, "00:00:05")

    def test_start_initiates_time_tracking_for_total(self):
        self.stopwatch.start()
        self.advance_time("00:00:23")
        self.assertEqual(self.stopwatch.total, "00:00:23")

    def test_start_cannot_be_called_from_running_state(self):
        self.stopwatch.start()
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.start()
        self.assertEqual(
            str(err.exception), "cannot start an already running stopwatch"
        )

    def test_stop_from_running_state_changes_state_to_stopped(self):
        self.stopwatch.start()
        self.stopwatch.stop()
        self.assertEqual(self.stopwatch.state, "stopped")

    def test_stop_pauses_time_tracking_for_current_lap(self):
        self.stopwatch.start()
        self.advance_time("00:00:05")
        self.stopwatch.stop()
        self.advance_time("00:00:08")
        self.assertEqual(self.stopwatch.current_lap, "00:00:05")

    def test_stop_pauses_time_tracking_for_total(self):
        self.stopwatch.start()
        self.advance_time("00:00:13")
        self.stopwatch.stop()
        self.advance_time("00:00:44")
        self.assertEqual(self.stopwatch.total, "00:00:13")

    def test_stop_cannot_be_called_from_ready_state(self):
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.stop()
        self.assertEqual(
            str(err.exception), "cannot stop a stopwatch that is not running"
        )

    def test_stop_cannot_be_called_from_stopped_state(self):
        self.stopwatch.start()
        self.stopwatch.stop()
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.stop()
        self.assertEqual(
            str(err.exception), "cannot stop a stopwatch that is not running"
        )

    def test_start_from_stopped_state_changes_state_to_running(self):
        self.stopwatch.start()
        self.stopwatch.stop()
        self.stopwatch.start()
        self.assertEqual(self.stopwatch.state, "running")

    def test_start_from_stopped_state_resumes_time_tracking_for_current_lap(self):
        self.stopwatch.start()
        self.advance_time("00:01:20")
        self.stopwatch.stop()
        self.advance_time("00:00:20")
        self.stopwatch.start()
        self.advance_time("00:00:08")
        self.assertEqual(self.stopwatch.current_lap, "00:01:28")

    def test_start_from_stopped_state_resumes_time_tracking_for_total(self):
        self.stopwatch.start()
        self.advance_time("00:00:23")
        self.stopwatch.stop()
        self.advance_time("00:00:44")
        self.stopwatch.start()
        self.advance_time("00:00:09")
        self.assertEqual(self.stopwatch.total, "00:00:32")

    def test_lap_adds_current_lap_to_previous_laps(self):
        self.stopwatch.start()
        self.advance_time("00:01:38")
        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["00:01:38"])

        self.advance_time("00:00:44")
        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["00:01:38", "00:00:44"])

    def test_lap_resets_current_lap_and_resumes_time_tracking(self):
        self.stopwatch.start()
        self.advance_time("00:08:22")
        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.current_lap, "00:00:00")

        self.advance_time("00:00:15")
        self.assertEqual(self.stopwatch.current_lap, "00:00:15")

    def test_lap_continues_time_tracking_for_total(self):
        self.stopwatch.start()
        self.advance_time("00:00:22")
        self.stopwatch.lap()
        self.advance_time("00:00:33")
        self.assertEqual(self.stopwatch.total, "00:00:55")

    def test_lap_cannot_be_called_from_ready_state(self):
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.lap()
        self.assertEqual(
            str(err.exception), "cannot lap a stopwatch that is not running"
        )

    def test_lap_cannot_be_called_from_stopped_state(self):
        self.stopwatch.start()
        self.stopwatch.stop()
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.lap()
        self.assertEqual(
            str(err.exception), "cannot lap a stopwatch that is not running"
        )

    def test_stop_does_not_change_previous_laps(self):
        self.stopwatch.start()
        self.advance_time("00:11:22")
        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["00:11:22"])

        self.stopwatch.stop()
        self.assertEqual(self.stopwatch.previous_laps, ["00:11:22"])

    def test_reset_from_stopped_state_changes_state_to_ready(self):
        self.stopwatch.start()
        self.stopwatch.stop()
        self.stopwatch.reset()
        self.assertEqual(self.stopwatch.state, "ready")

    def test_reset_resets_current_lap(self):
        self.stopwatch.start()
        self.advance_time("00:00:10")
        self.stopwatch.stop()
        self.stopwatch.reset()
        self.assertEqual(self.stopwatch.current_lap, "00:00:00")

    def test_reset_clears_previous_laps(self):
        self.stopwatch.start()
        self.advance_time("00:00:10")
        self.stopwatch.lap()
        self.advance_time("00:00:20")
        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["00:00:10", "00:00:20"])

        self.stopwatch.stop()
        self.stopwatch.reset()
        self.assertEqual(self.stopwatch.previous_laps, [])

    def test_reset_cannot_be_called_from_ready_state(self):
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.reset()
        self.assertEqual(
            str(err.exception), "cannot reset a stopwatch that is not stopped"
        )

    def test_reset_cannot_be_called_from_running_state(self):
        self.stopwatch.start()
        with self.assertRaises(RuntimeError) as err:
            self.stopwatch.reset()
        self.assertEqual(
            str(err.exception), "cannot reset a stopwatch that is not stopped"
        )

    def test_supports_very_long_laps(self):
        self.stopwatch.start()
        self.advance_time("01:23:45")
        self.assertEqual(self.stopwatch.current_lap, "01:23:45")

        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["01:23:45"])

        self.advance_time("04:01:40")
        self.assertEqual(self.stopwatch.current_lap, "04:01:40")

        self.assertEqual(self.stopwatch.total, "05:25:25")

        self.stopwatch.lap()
        self.assertEqual(self.stopwatch.previous_laps, ["01:23:45", "04:01:40"])

        self.advance_time("08:43:05")
        self.assertEqual(self.stopwatch.current_lap, "08:43:05")

        self.assertEqual(self.stopwatch.total, "14:08:30")

        self.stopwatch.lap()
        self.assertEqual(
            self.stopwatch.previous_laps, ["01:23:45", "04:01:40", "08:43:05"]
        )

    def test_stop_after_resuming_does_not_double_count_previously_tracked_time(self):
        self.stopwatch.start()
        self.advance_time("00:00:05")
        self.stopwatch.stop()
        self.advance_time("00:00:20")
        self.stopwatch.start()
        self.advance_time("00:00:03")
        self.stopwatch.stop()
        self.assertEqual(self.stopwatch.state, "stopped")

        self.assertEqual(self.stopwatch.current_lap, "00:00:08")

        self.assertEqual(self.stopwatch.total, "00:00:08")
