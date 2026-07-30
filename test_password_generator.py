"""Tests unitaires pour password_generator.py"""

import string
import unittest

from password_generator import generate_password


class TestGeneratePassword(unittest.TestCase):

    def test_default_length(self):
        pwd = generate_password()
        self.assertEqual(len(pwd), 16)

    def test_custom_length(self):
        pwd = generate_password(length=20)
        self.assertEqual(len(pwd), 20)

    def test_length_too_short_raises(self):
        with self.assertRaises(ValueError):
            generate_password(length=4)

    def test_contains_all_categories_with_symbols(self):
        pwd = generate_password(length=32, use_symbols=True)
        self.assertTrue(any(c in string.ascii_lowercase for c in pwd))
        self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
        self.assertTrue(any(c in string.digits for c in pwd))

    def test_no_symbols_excludes_punctuation(self):
        pwd = generate_password(length=32, use_symbols=False)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(c in allowed for c in pwd))

    def test_two_calls_are_different(self):
        # Non déterministe par nature, mais la probabilité de collision
        # est négligeable pour un mot de passe de longueur raisonnable.
        pwd1 = generate_password(length=20)
        pwd2 = generate_password(length=20)
        self.assertNotEqual(pwd1, pwd2)


if __name__ == "__main__":
    unittest.main()
