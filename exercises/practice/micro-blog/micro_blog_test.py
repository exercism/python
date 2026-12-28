# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/micro-blog/canonical-data.json
# File last updated on 2026-12-28

import unittest

from micro_blog import (
    truncate,
)


class MicroBlogTest(unittest.TestCase):

    def test_english_language_short(self):
        self.assertEqual(truncate("Hi"), "Hi")

    def test_english_language_long(self):
        self.assertEqual(truncate("Hello there"), "Hello")

    def test_german_language_short_broth(self):
        self.assertEqual(truncate("brühe"), "brühe")

    def test_bulgarian_language_short_good(self):
        self.assertEqual(truncate("Добър"), "Добър")

    def test_greek_language_short_health(self):
        self.assertEqual(truncate("υγειά"), "υγειά")

    def test_maths_short(self):
        self.assertEqual(truncate("a=πr²"), "a=πr²")

    def test_maths_long(self):
        self.assertEqual(truncate("∅⊊ℕ⊊ℤ⊊ℚ⊊ℝ⊊ℂ"), "∅⊊ℕ⊊ℤ")

    def test_emoji_short(self):
        self.assertEqual(truncate("💇"), "💇")

    def test_emoji_long(self):
        self.assertEqual(truncate("❄🌡🤧🤒🏥🕰😀"), "❄🌡🤧🤒🏥")

    def test_royal_flush(self):
        self.assertEqual(truncate("🃎🂸🃅🃋🃍🃁🃊"), "🃎🂸🃅🃋🃍")

    # Additional tests for this track

    def test_german_language_long_reimplemented(self):
        self.assertEqual(truncate("Bärteppich"), "Bärte")

    def test_kannada_is_the_book_in_the_bag(self):
        self.assertEqual(truncate("ಪುತಕ ವುರಲ್ಲಿ ಇದೆಯಾ?"), "ಪುತಕ ವು")

    def test_hindi_the_milk_vendor_is_strong(self):
        self.assertEqual(truncate("दुग्धविक्रेता मजबूत है।"), "दुग्धविक्रेता")

    def test_i_am_the_king_of_the_chickens(self):
        self.assertEqual(truncate("I am the king of the chickens."), "I am")

    def test_urdu_my_hovercraft_is_full_of_eels(self):
        self.assertEqual(truncate("میرا ہوور کرافٹ ایلوں سے بھرا ہوا ہے۔"), "میرا ")

    def test_hungarian_my_hovercraft_is_full_of_eels(self):
        self.assertEqual(truncate("A légpárnás hajóm tele van angolnákkal."), "A lég")

    def test_amharic_my_hovercraft_is_full_of_snakes(self):
        self.assertEqual(truncate("የኔ ማንዣበቢያ መኪና በእባቦች ተሞልቷል"), "የኔ ማን")

    def test_burmese_my_airboat_is_full_of_fish(self):
        self.assertEqual(
            truncate("ကျွန်တော်ရဲ့ လေစီးယာဉ်မှာ ငါးရှင့်တွေအပြည့်ရှိနေပါတယ်။"),
            "ကျွန်တော်ရဲ့",
        )

    def test_cantonese_my_hovercraft_is_completely_filled_with_eels(self):
        self.assertEqual(truncate("我隻氣墊船裝滿晒鰻"), "我隻氣墊船")

    def test_japanese_my_hovercraft_is_full_of_eels(self):
        self.assertEqual(truncate("私のホバークラフトは鰻でいっぱいです"), "私のホバー")

    def test_korean_so_long_and_thanks_for_all_the_fish(self):
        self.assertEqual(truncate("t안녕히, 그리고 물고기는 고마웠어요"), "t안녕히,")

    def test_emoji_hungarian_phrasebook_spaceship_eel(self):
        self.assertEqual(truncate("😱🇭🇺📒🛸🐍⁉️️"), "😱🇭🇺📒🛸🐍")

    def test_kurdish_goodbye_and_thanks_for_all_the_fish(self):
        self.assertEqual(truncate("خوات لەگەڵ، و سوپاس بۆ هەموو ماسییەکان."), "خوات ")

    def test_khmer_i_am_the_king_of_the_chickens(self):
        self.assertEqual(truncate("ខ្ញុំគឺជាស្តេចនៃសត្វមាន់។"), "ខ្ញុំគឺជាស្តេច")

    def test_english_with_ascii_whitespace(self):
        self.assertEqual(truncate(" I\t "), " I")

    def test_english_with_unicode_whitespace(self):
        self.assertEqual(truncate("\u2003\u2006I\u200a\u202f"), "\u2003\u2006I")

    def test_amharic_with_unicode_whitespace(self):
        self.assertEqual(truncate("\u205fእኔ\u2004\u2008"), "\u205fእኔ")

    def test_urdu_with_unicode_whitespace(self):
        self.assertEqual(truncate("\u2007میں\u3000"), "میں\u3000")

    def test_hebrew_with_ascii_whitespace(self):
        self.assertEqual(truncate(" אני\t"), "אני\t")
