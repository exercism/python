# These tests are auto-generated with test data from:
# https://github.com/exercism/problem-specifications/tree/main/exercises/protein-translation/canonical-data.json
# File last updated on 2026-12-30

import unittest

from protein_translation import (
    proteins,
)


class ProteinTranslationTest(unittest.TestCase):

    def test_methionine_rna_sequence(self):
        self.assertEqual(proteins("AUG"), ["Methionine"])

    def test_phenylalanine_rna_sequence_1(self):
        self.assertEqual(proteins("UUU"), ["Phenylalanine"])

    def test_phenylalanine_rna_sequence_2(self):
        self.assertEqual(proteins("UUC"), ["Phenylalanine"])

    def test_leucine_rna_sequence_1(self):
        self.assertEqual(proteins("UUA"), ["Leucine"])

    def test_leucine_rna_sequence_2(self):
        self.assertEqual(proteins("UUG"), ["Leucine"])

    def test_serine_rna_sequence_1(self):
        self.assertEqual(proteins("UCU"), ["Serine"])

    def test_serine_rna_sequence_2(self):
        self.assertEqual(proteins("UCC"), ["Serine"])

    def test_serine_rna_sequence_3(self):
        self.assertEqual(proteins("UCA"), ["Serine"])

    def test_serine_rna_sequence_4(self):
        self.assertEqual(proteins("UCG"), ["Serine"])

    def test_tyrosine_rna_sequence_1(self):
        self.assertEqual(proteins("UAU"), ["Tyrosine"])

    def test_tyrosine_rna_sequence_2(self):
        self.assertEqual(proteins("UAC"), ["Tyrosine"])

    def test_cysteine_rna_sequence_1(self):
        self.assertEqual(proteins("UGU"), ["Cysteine"])

    def test_cysteine_rna_sequence_2(self):
        self.assertEqual(proteins("UGC"), ["Cysteine"])

    def test_tryptophan_rna_sequence(self):
        self.assertEqual(proteins("UGG"), ["Tryptophan"])

    def test_stop_codon_rna_sequence_1(self):
        self.assertEqual(proteins("UAA"), [])

    def test_stop_codon_rna_sequence_2(self):
        self.assertEqual(proteins("UAG"), [])

    def test_stop_codon_rna_sequence_3(self):
        self.assertEqual(proteins("UGA"), [])

    def test_sequence_of_two_protein_codons_translates_into_proteins(self):
        self.assertEqual(proteins("UUUUUU"), ["Phenylalanine", "Phenylalanine"])

    def test_sequence_of_two_different_protein_codons_translates_into_proteins(self):
        self.assertEqual(proteins("UUAUUG"), ["Leucine", "Leucine"])

    def test_translate_rna_strand_into_correct_protein_list(self):
        self.assertEqual(
            proteins("AUGUUUUGG"), ["Methionine", "Phenylalanine", "Tryptophan"]
        )

    def test_translation_stops_if_stop_codon_at_beginning_of_sequence(self):
        self.assertEqual(proteins("UAGUGG"), [])

    def test_translation_stops_if_stop_codon_at_end_of_two_codon_sequence(self):
        self.assertEqual(proteins("UGGUAG"), ["Tryptophan"])

    def test_translation_stops_if_stop_codon_at_end_of_three_codon_sequence(self):
        self.assertEqual(proteins("AUGUUUUAA"), ["Methionine", "Phenylalanine"])

    def test_translation_stops_if_stop_codon_in_middle_of_three_codon_sequence(self):
        self.assertEqual(proteins("UGGUAGUGG"), ["Tryptophan"])

    def test_translation_stops_if_stop_codon_in_middle_of_six_codon_sequence(self):
        self.assertEqual(
            proteins("UGGUGUUAUUAAUGGUUU"), ["Tryptophan", "Cysteine", "Tyrosine"]
        )

    def test_sequence_of_two_non_stop_codons_does_not_translate_to_a_stop_codon(self):
        self.assertEqual(proteins("AUGAUG"), ["Methionine", "Methionine"])
