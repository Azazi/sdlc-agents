import unittest

from textkit.text import slugify, truncate


class SlugifyTest(unittest.TestCase):
    def test_given_mixed_text_when_slugified_then_lowercase_hyphenated(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_given_only_symbols_when_slugified_then_empty(self):
        self.assertEqual(slugify("!!!"), "")


class TruncateTest(unittest.TestCase):
    def test_given_longer_text_when_truncated_then_exact_limit_with_suffix(self):
        self.assertEqual(truncate("abcdefgh", 6), "abc...")

    def test_given_limit_below_suffix_when_truncated_then_raises(self):
        with self.assertRaises(ValueError):
            truncate("abc", 2)

if __name__ == "__main__":
    unittest.main()
