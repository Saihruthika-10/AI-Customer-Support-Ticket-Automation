import unittest
from utils.ticket_engine import classify_ticket, suggest_reply

class TicketEngineTests(unittest.TestCase):
    def test_billing_category(self):
        category, priority = classify_ticket("I need a refund for a payment")
        self.assertEqual(category, "Billing")

    def test_urgent_priority(self):
        category, priority = classify_ticket("Urgent: I cannot access my account")
        self.assertEqual(priority, "High")

    def test_general_fallback(self):
        category, priority = classify_ticket("Hello, I have a question")
        self.assertEqual(category, "General Inquiry")

    def test_reply_is_draft(self):
        self.assertIn("Thank you", suggest_reply("Billing", "refund"))

if __name__ == "__main__":
    unittest.main()
