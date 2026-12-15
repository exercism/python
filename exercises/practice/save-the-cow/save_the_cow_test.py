# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/save-the-cow/canonical-data.json
# File last updated on 2026-12-15

import unittest
from save_the_cow import GameOverError, GameStatus, SaveTheCow


class SaveTheCowTest(unittest.TestCase):
    def test_initially_9_failures_are_allowed_and_no_letters_are_guessed(self):
        game = SaveTheCow("loot")
        for item in []:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 9)
        self.assertEqual(game.get_status(), GameStatus.ONGOING)
        self.assertEqual(game.get_masked_word(), "____")

    def test_after_10_failures_the_game_is_over(self):
        game = SaveTheCow("loot")
        for item in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 0)
        self.assertEqual(game.get_status(), GameStatus.LOSE)
        self.assertEqual(game.get_masked_word(), "____")

    def test_losing_with_several_correct_guesses(self):
        game = SaveTheCow("loot")
        for item in ["t", "o", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 0)
        self.assertEqual(game.get_status(), GameStatus.LOSE)
        self.assertEqual(game.get_masked_word(), "_oot")

    def test_feeding_a_correct_letter_removes_underscores(self):
        game = SaveTheCow("loot")
        for item in ["t"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 9)
        self.assertEqual(game.get_status(), GameStatus.ONGOING)
        self.assertEqual(game.get_masked_word(), "___t")

    def test_feeding_a_correct_letter_twice_counts_as_a_failure(self):
        game = SaveTheCow("loot")
        for item in ["t", "t"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 8)
        self.assertEqual(game.get_status(), GameStatus.ONGOING)
        self.assertEqual(game.get_masked_word(), "___t")

    def test_guessing_a_repeated_letter_reveals_all_instances(self):
        game = SaveTheCow("loot")
        for item in ["t", "t", "o"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 8)
        self.assertEqual(game.get_status(), GameStatus.ONGOING)
        self.assertEqual(game.get_masked_word(), "_oot")

    def test_getting_all_the_letters_right_makes_for_a_win(self):
        game = SaveTheCow("loot")
        for item in ["t", "t", "o", "l"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 8)
        self.assertEqual(game.get_status(), GameStatus.WIN)
        self.assertEqual(game.get_masked_word(), "loot")

    def test_winning_on_the_last_guess_is_still_a_win(self):
        game = SaveTheCow("loot")
        for item in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "t", "o", "l"]:
            game.guess(item)

        self.assertEqual(game.remaining_guesses, 0)
        self.assertEqual(game.get_status(), GameStatus.WIN)
        self.assertEqual(game.get_masked_word(), "loot")

    def test_guessing_after_a_lose_is_error(self):
        game = SaveTheCow("loot")
        with self.assertRaises(GameOverError) as err:
            for item in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"]:
                game.guess(item)

            self.assertEqual(type(err.exception), GameOverError)
            self.assertEqual(
                err.exception.args[0], "You cannot guess after the game is over."
            )

    def test_guessing_after_a_win_is_error(self):
        game = SaveTheCow("loot")
        with self.assertRaises(GameOverError) as err:
            for item in ["t", "o", "l", "l"]:
                game.guess(item)

            self.assertEqual(type(err.exception), GameOverError)
            self.assertEqual(
                err.exception.args[0], "You cannot guess after the game is over."
            )
