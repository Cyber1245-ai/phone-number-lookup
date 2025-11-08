"""
Unit tests for lookup.py
"""

import unittest
from lookup import parse_number, lookup_number


class TestParseNumber(unittest.TestCase):

    def test_valid_us_e164(self):
        parsed = parse_number("+12025551234")
        self.assertIsNotNone(parsed)

    def test_valid_us_local(self):
        parsed = parse_number("2025551234")
        self.assertIsNotNone(parsed)

    def test_invalid_number(self):
        parsed = parse_number("not-a-number")
        self.assertIsNone(parsed)

    def test_international_number(self):
        parsed = parse_number("+447911123456")
        self.assertIsNotNone(parsed)


class TestLookupNumber(unittest.TestCase):

    def test_valid_number_returns_dict(self):
        result = lookup_number("+12025551234")
        self.assertIn("phone_number", result)
        self.assertIn("valid", result)
        self.assertIn("line_type", result)

    def test_invalid_number_returns_error(self):
        result = lookup_number("000")
        self.assertFalse(result.get("valid", True))

    def test_us_number_country_code(self):
        result = lookup_number("+12025551234")
        if result.get("valid"):
            self.assertEqual(result.get("country_code"), "US")

    def test_uk_number_country_code(self):
        result = lookup_number("+447911123456")
        if result.get("valid"):
            self.assertEqual(result.get("country_code"), "GB")


if __name__ == "__main__":
    unittest.main()
