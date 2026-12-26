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


if __name__ == "__main__":
    unittest.main()
