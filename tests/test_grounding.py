import unittest
from grok_structured_client import verify_numbers_grounded_in_text


class TestNumericGrounding(unittest.TestCase):
    def test_grounded_numbers_pass(self):
        source = "Quarterly report: Contract value Rs 1,250.50 Cr across 36 months."
        payload = {"contract_value": "1250.50", "duration_months": 36, "notes": "N/A"}
        self.assertTrue(
            verify_numbers_grounded_in_text(payload, source, fields=["contract_value", "duration_months"])
        )

    def test_ungrounded_number_blocked(self):
        source = "Company announces new regional expansion in Q4."
        payload = {"target_value": "499.00", "status": "ACTIVE"}
        self.assertFalse(
            verify_numbers_grounded_in_text(payload, source, fields=["target_value"])
        )

    def test_na_fields_pass(self):
        source = "No numeric values disclosed in announcement."
        payload = {"target_value": "N/A"}
        self.assertTrue(
            verify_numbers_grounded_in_text(payload, source, fields=["target_value"])
        )


if __name__ == "__main__":
    unittest.main()
