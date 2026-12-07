import unittest

from textkit.text import slugify


class SlugifyTest(unittest.TestCase):
    def test_given_mixed_text_when_slugified_then_lowercase_hyphenated(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_given_only_symbols_when_slugified_then_empty(self):
        self.assertEqual(slugify("!!!"), "")


if __name__ == "__main__":
    unittest.main()
