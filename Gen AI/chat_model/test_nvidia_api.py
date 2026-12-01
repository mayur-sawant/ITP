import unittest
from unittest.mock import patch

from langchain_core.runnables import RunnableLambda

from nvidia_api import create_support_chain, detect_intent


class DetectIntentTests(unittest.TestCase):
    def test_detects_common_support_topics(self):
        examples = {
            "Can I get a refund for this?": "returns",
            "Can you cancel my order?": "cancellations",
            "Where is my order?": "orders",
            "My delivery is late": "shipping",
            "I was charged twice": "payments",
            "Is this product available in blue?": "products",
            "How can I contact customer service?": "general",
        }

        for prompt, expected_intent in examples.items():
            with self.subTest(prompt=prompt):
                self.assertEqual(detect_intent(prompt), expected_intent)

    def test_returns_intent_takes_precedence_over_order(self):
        self.assertEqual(detect_intent("I want to return my order"), "returns")


class ConditionalChainTests(unittest.TestCase):
    def test_routes_order_question_to_order_support_instructions(self):
        prompt_echo_model = RunnableLambda(
            lambda prompt_value: prompt_value.to_messages()[0].content
        )
        with patch("nvidia_api.create_model", return_value=prompt_echo_model):
            chain = create_support_chain()

        response = chain.invoke({"question": "Where is my order?", "history": []})
        self.assertIn("You do not have access to order systems", response)


if __name__ == "__main__":
    unittest.main()
