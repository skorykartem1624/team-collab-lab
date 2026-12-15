import unittest
from password_checker import check_password_strength


class TestPasswordChecker(unittest.TestCase):
    """Unit tests for check_password_strength."""

    def test_empty_string_is_weak(self):
        self.assertEqual(check_password_strength(""), "Weak")

    def test_short_password_with_upper_and_digit_is_weak(self):
        self.assertEqual(check_password_strength("Abc1234"), "Weak")

    def test_eight_chars_no_upper_no_digit_is_medium(self):
        self.assertEqual(check_password_strength("abcdefgh"), "Medium")

    def test_eight_chars_only_digit_is_medium(self):
        self.assertEqual(check_password_strength("abcdefg1"), "Medium")

    def test_eight_chars_only_upper_is_medium(self):
        self.assertEqual(check_password_strength("Abcdefgh"), "Medium")

    def test_eight_chars_with_upper_and_digit_is_strong(self):
        self.assertEqual(check_password_strength("Abcdefg1"), "Strong")

    def test_longer_strong_password_is_strong(self):
        self.assertEqual(check_password_strength("MyPassw0rd!"), "Strong")


if __name__ == "__main__":
    unittest.main()
    