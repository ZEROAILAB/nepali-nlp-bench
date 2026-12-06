import unittest

from nepali_nlp_bench import (
    character_error_rate,
    word_error_rate,
    exact_match,
    evaluate_corpus,
    levenshtein_distance,
)


class TestLevenshtein(unittest.TestCase):

    def test_identical_strings(self):
        self.assertEqual(levenshtein_distance("nepal", "nepal"), 0)

    def test_substitution(self):
        self.assertEqual(levenshtein_distance("cat", "cut"), 1)

    def test_insertion(self):
        self.assertEqual(levenshtein_distance("cat", "cats"), 1)

    def test_deletion(self):
        self.assertEqual(levenshtein_distance("cats", "cat"), 1)


class TestCharacterErrorRate(unittest.TestCase):

    def test_identical_nepali_text(self):
        self.assertEqual(character_error_rate("नेपाल", "नेपाल"), 0.0)

    def test_character_substitution(self):
        self.assertAlmostEqual(character_error_rate("नेपाल", "नेपल"), 0.2)

    def test_empty_strings(self):
        self.assertEqual(character_error_rate("", ""), 0.0)

    def test_empty_reference(self):
        self.assertEqual(character_error_rate("", "नेपाल"), float("inf"))


class TestWordErrorRate(unittest.TestCase):

    def test_identical_sentences(self):
        self.assertEqual(word_error_rate("नेपाल राम्रो छ", "नेपाल राम्रो छ"), 0.0)

    def test_word_substitution(self):
        self.assertAlmostEqual(word_error_rate("म नेपाल जान्छु", "म भारत जान्छु"), 1 / 3)

    def test_whitespace_handling(self):
        self.assertEqual(word_error_rate("म नेपाल", "म   नेपाल"), 0.0)


class TestExactMatch(unittest.TestCase):

    def test_exact_match(self):
        self.assertTrue(exact_match("नमस्ते", "नमस्ते"))

    def test_different_text(self):
        self.assertFalse(exact_match("नेपाल", "नेपाली"))

    def test_empty_match(self):
        self.assertTrue(exact_match("", ""))


class TestCorpusEvaluation(unittest.TestCase):

    def test_aggregate_metrics(self):
        result = evaluate_corpus(
            ["नेपाल राम्रो छ", "म नेपालमा छु"],
            ["नेपाल राम्रो छ", "म भारतमा छु"],
        )

        self.assertEqual(result["samples"], 2)
        self.assertEqual(result["exact_match_accuracy"], 0.5)
        self.assertGreater(result["corpus_cer"], 0)
        self.assertGreater(result["corpus_wer"], 0)

    def test_mismatched_lengths(self):
        with self.assertRaises(ValueError):
            evaluate_corpus(["नेपाल"], [])

    def test_empty_corpus(self):
        with self.assertRaises(ValueError):
            evaluate_corpus([], [])


if __name__ == "__main__":
    unittest.main()
