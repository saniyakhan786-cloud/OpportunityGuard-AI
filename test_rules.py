import unittest
from rules import assess_opportunity

class TestOpportunityGuard(unittest.TestCase):
    def test_password_request_is_high_risk(self):
        self.assertEqual(assess_opportunity({"asks_password": True})["level"], "high")

    def test_otp_request_is_high_risk(self):
        self.assertEqual(assess_opportunity({"asks_otp": True})["level"], "high")

    def test_fee_needs_review(self):
        self.assertEqual(assess_opportunity({"fee": 1500})["level"], "review")

if __name__ == "__main__":
    unittest.main()
