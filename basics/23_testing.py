# TESTING: code that checks your code. unittest comes with Python

import unittest


# The function being tested
def clean_barcode(value):
    """Return a 12-digit barcode, or "" when the value is not usable."""
    text = value.strip()
    if not text.isdigit() or len(text) > 12:
        return ""
    return text.zfill(12)


# Each method that starts with test_ is one test
class CleanBarcodeTests(unittest.TestCase):
    def test_keeps_12_digits(self):
        self.assertEqual(clean_barcode("012345678905"), "012345678905")

    def test_adds_zeros_to_short_value(self):
        self.assertEqual(clean_barcode("12345"), "000000012345")

    def test_removes_outer_spaces(self):
        self.assertEqual(clean_barcode(" 012345678905 "), "012345678905")

    def test_rejects_letters(self):
        self.assertEqual(clean_barcode("ABC123"), "")

    def test_rejects_empty_value(self):
        self.assertEqual(clean_barcode(""), "")

    def test_rejects_13_digits(self):
        self.assertEqual(clean_barcode("1234567890123"), "")


# This part runs only when you run this file, not when you import it.
# To see a test fail, change zfill(12) to zfill(13) and run again
if __name__ == "__main__":
    unittest.main(verbosity=2)
