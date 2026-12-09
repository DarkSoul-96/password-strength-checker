import unittest

from password_strength import check_password


class PasswordStrengthTests(unittest.TestCase):
    def test_common_password_is_weak(self):
        self.assertLessEqual(check_password("password")["score"], 1)

    def test_long_passphrase_is_stronger(self):
        weak = check_password("abc123")["entropy_bits"]
        strong = check_password("correct horse battery staple")["entropy_bits"]
        self.assertGreater(strong, weak)

    def test_mixed_long_password_scores_high(self):
        result = check_password("X7!qP9#mZ2$vL8&nR4")
        self.assertGreaterEqual(result["score"], 3)

    def test_empty_password(self):
        self.assertEqual(check_password("")["score"], 0)


if __name__ == "__main__":
    unittest.main()
