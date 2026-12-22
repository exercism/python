# These tests are auto-generated with test data from:
# exercises/practice/reverse-string-unicode-style/.meta/track_only_test_data.json
# File last updated on 2026-12-22

import unittest

from reverse_string_unicode import (
    reverse,
)


class ReverseStringUnicodeStyleTest(unittest.TestCase):
    def test_an_empty_string(self):
        self.assertEqual(reverse(""), "")

    def test_an_ascii_only_string(self):
        self.assertEqual(reverse("unicorn"), "nrocinu")

    def test_an_ascii_only_string_with_spaces_and_punctuation(self):
        self.assertEqual(
            reverse("I am king of the chickens!"), "!snekcihc eht fo gnik ma I"
        )

    def test_french_idiom_with_punctuation(self):
        self.assertEqual(
            reverse("Ça ne casse pas trois pattes à un canard."),
            ".dranac nu à settap siort sap essac en aÇ",
        )

    def test_emoji_only(self):
        self.assertEqual(
            reverse("🇧🇬🇬🇪🇺🇸👨‍👩‍👧👩🏻‍💻👨🏾‍💻👍🏼👎🏾👍🏼"),
            "👍🏼👎🏾👍🏼👨🏾‍💻👩🏻‍💻👨‍👩‍👧🇺🇸🇬🇪🇧🇬",
        )

    def test_english_and_emoji_with_punctuation(self):
        self.assertEqual(
            reverse("Oh, hello 🇬🇪and good-by 🇧🇬."), ".🇧🇬 yb-doog dna🇬🇪 olleh ,hO"
        )

    def test_kannada_is_the_book_in_the_bag(self):
        self.assertEqual(reverse("ಪುತಕ ವುರಲ್ಲಿ ಇದೆಯಾ?"), "?ಯಾದೆಇ ಲಿಲ್ರವು ಕತಪು")

    def test_hindi_the_milk_vendor_is_strong(self):
        self.assertEqual(reverse("दुग्धविक्रेता मजबूत है।"), "।है तबूजम ताक्रेविग्धदु")

    def test_urdu_my_hovercraft_is_full_of_eels(self):
        self.assertEqual(
            reverse("میرا ہوور کرافٹ ایلوں سے بھرا ہوا ہے۔"),
            "۔ےہ اوہ ارھب ےس ںولیا ٹفارک رووہ اریم",
        )

    def test_greek_he_runs_but_never_arrives(self):
        self.assertEqual(
            reverse("τρἐχει και δεν φτἀνει💨🏃🏽"), "🏃🏽💨ιενἀτφ νεδ ιακ ιεχἐρτ"
        )

    def test_cantonese_i_died_laughing(self):
        self.assertEqual(reverse("笑死我啦！🕱"), "🕱！啦我死笑")

    def test_mandarin_riding_a_donkey_to_find_a_horse(self):
        self.assertEqual(reverse("骑驴找马"), "马找驴骑")

    def test_japanese_kaibun_the_dace_is_over(self):
        self.assertEqual(reverse("ダンスが済んだ"), "だん済がスンダ")

    def test_hungarian_my_hovercraft_is_full_of_eels(self):
        self.assertEqual(
            reverse("A légpárnás hajóm tele van angolnákkal."),
            ".lakkánlogna nav elet mójah sánrápgél A",
        )

    def test_korean_hoemun_everyone_is_asleep(self):
        self.assertEqual(reverse("다들잠들다"), "다들잠들다")

    def test_burmese_my_airboat_is_full_of_fish(self):
        self.assertEqual(
            reverse("ကျွန်တော်ရဲ့ လေစီးယာဉ်မှာ ငါးရှင့်တွေအပြည့်ရှိနေပါတယ်။"),
            "။ယ်တါပနေရှိည့်ပြအတွေင့်ရှးါင ာမှဉ်ာယးစီလေ ရဲ့ာ်တေန်ကျွ",
        )

    def test_thai_ride_an_elephant_to_catch_grasshoppers(self):
        self.assertEqual(reverse("ขี่ช้างไปจับตั๊กแตน"), "นตแกตั๊บจัปไงาช้ขี่")

    def test_decomposed_latin_accent(self):
        self.assertEqual(reverse("éx"), "xé")

    def test_multiple_combining_marks_preserving_order(self):
        self.assertEqual(reverse("ạ́b"), "bạ́")

    def test_decomposed_hangul_syllable(self):
        self.assertEqual(reverse("각x"), "x각")

    def test_keycap_emoji(self):
        self.assertEqual(reverse("1️⃣x"), "x1️⃣")

    def test_emoji_variation_selector(self):
        self.assertEqual(reverse("✈️x"), "x✈️")
