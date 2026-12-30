import unittest

from split_text import split_text


class SplitTextTests(unittest.TestCase):
    def test_empty_text_returns_empty_list_before_validating_arguments(self):
        self.assertEqual(split_text("", 0, -1), [])

    def test_non_empty_text_rejects_invalid_max_length(self):
        for max_length in (0, -1):
            with self.subTest(max_length=max_length):
                with self.assertRaises(ValueError):
                    split_text("abc", max_length, 0)

    def test_non_empty_text_rejects_invalid_overlap(self):
        for overlap in (-1, 3, 4):
            with self.subTest(overlap=overlap):
                with self.assertRaises(ValueError):
                    split_text("abcdef", 3, overlap)

    def test_text_shorter_than_or_equal_to_max_length_is_one_chunk(self):
        self.assertEqual(split_text("abc", 4, 1), ["abc"])
        self.assertEqual(split_text("abcd", 4, 1), ["abcd"])

    def test_zero_overlap_splits_at_max_length_without_repetition(self):
        self.assertEqual(split_text("abcde", 4, 0), ["abcd", "e"])

    def test_positive_overlap_is_preserved_without_gaps(self):
        chunks = split_text("abcdefgh", 4, 2)

        self.assertEqual(chunks, ["abcd", "cdef", "efgh"])
        self.assertTrue(all(left[-2:] == right[:2] for left, right in zip(chunks, chunks[1:])))
        self.assertEqual(chunks[0] + "".join(chunk[2:] for chunk in chunks[1:]), "abcdefgh")

    def test_single_character_chunks(self):
        self.assertEqual(split_text("abc", 1, 0), ["a", "b", "c"])

    def test_maximum_valid_overlap_still_advances_and_terminates(self):
        self.assertEqual(split_text("abcde", 3, 2), ["abc", "bcd", "cde"])


if __name__ == "__main__":
    unittest.main()
