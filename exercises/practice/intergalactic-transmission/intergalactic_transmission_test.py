# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/intergalactic-transmission/canonical-data.json
# File last updated on 2026-12-29

import unittest

from intergalactic_transmission import (
    decode_message,
    transmit_sequence,
)


class IntergalacticTransmissionTest(unittest.TestCase):
    def test_transmit_sequence_empty_message(self):
        result = transmit_sequence(bytes.fromhex(""))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex(""))

    def test_transmit_sequence_0x00_is_transmitted_as_0x0000(self):
        result = transmit_sequence(bytes.fromhex("00"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("00 00"))

    def test_transmit_sequence_0x02_is_transmitted_as_0x0300(self):
        result = transmit_sequence(bytes.fromhex("02"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("03 00"))

    def test_transmit_sequence_0x06_is_transmitted_as_0x0600(self):
        result = transmit_sequence(bytes.fromhex("06"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("06 00"))

    def test_transmit_sequence_0x05_is_transmitted_as_0x0581(self):
        result = transmit_sequence(bytes.fromhex("05"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("05 81"))

    def test_transmit_sequence_0x29_is_transmitted_as_0x2881(self):
        result = transmit_sequence(bytes.fromhex("29"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("28 81"))

    def test_transmit_sequence_0xc001c0de_is_transmitted_as_0xc000711be1(self):
        result = transmit_sequence(bytes.fromhex("c0 01 c0 de"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("c0 00 71 1b e1"))

    def test_transmit_sequence_six_byte_message(self):
        result = transmit_sequence(bytes.fromhex("47 72 65 61 74 21"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("47 b8 99 ac 17 a0 84"))

    def test_transmit_sequence_seven_byte_message(self):
        result = transmit_sequence(bytes.fromhex("47 72 65 61 74 31 21"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("47 b8 99 ac 17 a0 c5 42"))

    def test_transmit_sequence_eight_byte_message(self):
        result = transmit_sequence(bytes.fromhex("c0 01 13 37 c0 de 21 21"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("c0 00 44 66 7d 06 78 42 21 81"))

    def test_transmit_sequence_twenty_byte_message(self):
        result = transmit_sequence(
            bytes.fromhex("45 78 65 72 63 69 73 6d 20 69 73 20 61 77 65 73 6f 6d 65 21")
        )
        self.assertIsInstance(result, bytes)
        self.assertEqual(
            result,
            bytes.fromhex(
                "44 bd 18 af 27 1b a5 e7 6c 90 1b 2e 33 03 84 ee 65 b8 db ed d7 28 84"
            ),
        )

    def test_decode_message_empty_message(self):
        result = decode_message(bytes.fromhex(""))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex(""))

    def test_decode_message_zero_message(self):
        result = decode_message(bytes.fromhex("00 00"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("00"))

    def test_decode_message_0x0300_is_decoded_to_0x02(self):
        result = decode_message(bytes.fromhex("03 00"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("02"))

    def test_decode_message_0x0581_is_decoded_to_0x05(self):
        result = decode_message(bytes.fromhex("05 81"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("05"))

    def test_decode_message_0x2881_is_decoded_to_0x29(self):
        result = decode_message(bytes.fromhex("28 81"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("29"))

    def test_decode_message_first_byte_has_wrong_parity(self):
        with self.assertRaises(ValueError) as err:
            decode_message(bytes.fromhex("07 00"))
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "wrong parity")

    def test_decode_message_second_byte_has_wrong_parity(self):
        with self.assertRaises(ValueError) as err:
            decode_message(bytes.fromhex("03 68"))
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "wrong parity")

    def test_decode_message_0xcf4b00_is_decoded_to_0xce94(self):
        result = decode_message(bytes.fromhex("cf 4b 00"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("ce 94"))

    def test_decode_message_0xe2566500_is_decoded_to_0xe2ad90(self):
        result = decode_message(bytes.fromhex("e2 56 65 00"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("e2 ad 90"))

    def test_decode_message_six_byte_message(self):
        result = decode_message(bytes.fromhex("47 b8 99 ac 17 a0 84"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("47 72 65 61 74 21"))

    def test_decode_message_seven_byte_message(self):
        result = decode_message(bytes.fromhex("47 b8 99 ac 17 a0 c5 42"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("47 72 65 61 74 31 21"))

    def test_decode_message_last_byte_has_wrong_parity(self):
        with self.assertRaises(ValueError) as err:
            decode_message(bytes.fromhex("47 b8 99 ac 17 a0 c5 43"))
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "wrong parity")

    def test_decode_message_eight_byte_message(self):
        result = decode_message(bytes.fromhex("c0 00 44 66 7d 06 78 42 21 81"))
        self.assertIsInstance(result, bytes)
        self.assertEqual(result, bytes.fromhex("c0 01 13 37 c0 de 21 21"))

    def test_decode_message_twenty_byte_message(self):
        result = decode_message(
            bytes.fromhex(
                "44 bd 18 af 27 1b a5 e7 6c 90 1b 2e 33 03 84 ee 65 b8 db ed d7 28 84"
            )
        )
        self.assertIsInstance(result, bytes)
        self.assertEqual(
            result,
            bytes.fromhex(
                "45 78 65 72 63 69 73 6d 20 69 73 20 61 77 65 73 6f 6d 65 21"
            ),
        )

    def test_decode_message_wrong_parity_on_16th_byte(self):
        with self.assertRaises(ValueError) as err:
            decode_message(
                bytes.fromhex(
                    "44 bd 18 af 27 1b a5 e7 6c 90 1b 2e 33 03 84 ef 65 b8 db ed d7 28 84"
                )
            )
        self.assertEqual(type(err.exception), ValueError)
        self.assertEqual(err.exception.args[0], "wrong parity")
