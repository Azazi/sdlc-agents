import unittest

from textkit.text import slugify, truncate, word_count


class SlugifyTest(unittest.TestCase):
    def test_given_mixed_text_when_slugified_then_lowercase_hyphenated(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_given_only_symbols_when_slugified_then_empty(self):
        self.assertEqual(slugify("!!!"), "")

    def test_given_cap_on_a_hyphen_when_slugified_then_trailing_hyphen_stripped(self):
        self.assertEqual(slugify("Hello World", max_length=6), "hello")


class TruncateTest(unittest.TestCase):
    def test_given_longer_text_when_truncated_then_exact_limit_with_suffix(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_given_limit_below_suffix_when_truncated_then_raises(self):
        with self.assertRaises(ValueError):
            truncate("abc", 2)


class WordCountTest(unittest.TestCase):
    def test_given_mixed_whitespace_when_counted_then_runs_counted(self):
        self.assertEqual(word_count(" a  b\nc "), 3)

    def test_given_whitespace_only_when_counted_then_zero(self):
        self.assertEqual(word_count(" \n"), 0)


if __name__ == "__main__":
    unittest.main()
