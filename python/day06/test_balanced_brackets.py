import unittest
from balanced_brackets import is_balanced


class TestBalancedBrackets(unittest.TestCase):

    def test_simple(self):
        self.assertTrue(is_balanced("()"))

    def test_nested(self):
        self.assertTrue(is_balanced("({[]})"))

    def test_wrong_order(self):
        self.assertFalse(is_balanced("([)]"))

    def test_unclosed(self):
        self.assertFalse(is_balanced("((("))

    def test_extra_closing(self):
        self.assertFalse(is_balanced("())"))

    def test_empty(self):
        self.assertTrue(is_balanced(""))

    def test_expression(self):
        self.assertTrue(is_balanced("a+(b*c)"))


if __name__ == "__main__":
    unittest.main()