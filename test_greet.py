import unittest

from greet import greet


class GreetTest(unittest.TestCase):
    def test_plain_name(self):
        self.assertEqual(greet("Kai"), "Hello, Kai!")

    def test_name_with_surrounding_whitespace(self):
        self.assertEqual(greet(" Kai "), "Hello, Kai!")

    def test_empty_or_whitespace_name(self):
        self.assertEqual(greet(""), "Hello, guest!")
        self.assertEqual(greet("   "), "Hello, guest!")

    def test_explicit_en_locale(self):
        self.assertEqual(greet("Kai", locale="en"), "Hello, Kai!")
        self.assertEqual(greet("  Kai  ", locale="en"), "Hello, Kai!")
        self.assertEqual(greet("   ", locale="en"), "Hello, guest!")

    def test_zh_name(self):
        self.assertEqual(greet("小明", locale="zh"), "你好，小明！")

    def test_zh_name_with_surrounding_whitespace(self):
        self.assertEqual(greet("  小明  ", locale="zh"), "你好，小明！")

    def test_zh_empty_or_whitespace_name(self):
        self.assertEqual(greet("", locale="zh"), "你好，游客！")
        self.assertEqual(greet("   ", locale="zh"), "你好，游客！")

    def test_unsupported_locale(self):
        with self.assertRaises(ValueError):
            greet("Kai", locale="fr")

    def test_locale_is_keyword_only(self):
        with self.assertRaises(TypeError):
            greet("Kai", "zh")


if __name__ == "__main__":
    unittest.main()
