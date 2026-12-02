import os
import tempfile
import unittest
from unittest.mock import patch

TEMP_DIR = tempfile.TemporaryDirectory()
os.environ["RETAIL_DB_PATH"] = os.path.join(TEMP_DIR.name, "test.sqlite3")
os.environ["POLICY_CHROMA_PATH"] = os.path.join(TEMP_DIR.name, "chroma")
os.environ.pop("OPENAI_API_KEY", None)

from fastapi.testclient import TestClient

from app.database import get_table_counts, initialize_database
from app.main import app
from app.rag.pdf_loader import load_policy_pdfs


class RetailSupportApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        initialize_database()
        cls.client_context = TestClient(app)
        cls.client = cls.client_context.__enter__()
        response = cls.client.post(
            "/auth/login",
            json={"email": "demo@retail.test", "password": "Demo123!"},
        )
        cls.token = response.json()["access_token"]
        cls.headers = {"Authorization": f"Bearer {cls.token}"}

    @classmethod
    def tearDownClass(cls):
        cls.client_context.__exit__(None, None, None)
        TEMP_DIR.cleanup()

    def test_seed_contains_one_thousand_rows_per_demo_table(self):
        self.assertEqual(
            get_table_counts(),
            {"customers": 1000, "products": 1000, "orders": 1000, "order_items": 1000},
        )

    def test_policy_corpus_contains_fifty_readable_pdf_documents(self):
        documents = load_policy_pdfs()
        self.assertEqual(len(documents), 50)
        self.assertTrue(all(document["page"] == 1 for document in documents))

    def test_login_rejects_bad_credentials(self):
        response = self.client.post(
            "/auth/login",
            json={"email": "demo@retail.test", "password": "not-the-password"},
        )
        self.assertEqual(response.status_code, 401)

    def test_chat_requires_login(self):
        response = self.client.post("/chat", json={"message": "Where is my order?"})
        self.assertEqual(response.status_code, 401)

    def test_order_question_uses_customer_scoped_order(self):
        response = self.client.post(
            "/chat",
            headers=self.headers,
            json={"message": "Can you check my latest order?"},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["intent"], "order")
        self.assertIn("Order #1", payload["answer"])
        self.assertEqual(payload["llm_mode"], "local-demo")

    def test_return_question_uses_return_policy(self):
        response = self.client.post(
            "/chat",
            headers=self.headers,
            json={"message": "How do I return an item?"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["intent"], "returns")
        self.assertIn("30 days", response.json()["answer"])

    def test_policy_agent_returns_retrieved_citations(self):
        source = {
            "title": "Shipping",
            "content": "Standard shipping usually takes 3-5 business days.",
            "source": "shipping.pdf#page=2",
            "topic": "shipping",
            "page": 2,
            "score": 0.84,
            "retrieval_ms": 4.2,
        }
        with patch(
            "app.agents.policy_agent.retrieve_policies",
            return_value=[source],
        ) as retrieve:
            response = self.client.post(
                "/agents/policy",
                headers=self.headers,
                json={"question": "How long does shipping take?"},
            )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["agent"], "policy")
        self.assertEqual(payload["sources"], [source])
        self.assertIn("3-5 business days", payload["context"])
        retrieve.assert_called_once_with("How long does shipping take?")

    def test_non_policy_intents_do_not_call_policy_retrieval(self):
        with patch("app.agents.policy_agent.retrieve_policies") as retrieve:
            response = self.client.post(
                "/chat",
                headers=self.headers,
                json={"message": "Where is my latest order?"},
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["sources"], [])
        retrieve.assert_not_called()

    def test_stream_reports_specialist_and_response_progress(self):
        response = self.client.post(
            "/chat/stream",
            headers=self.headers,
            json={"message": "Where is my latest order?"},
        )
        self.assertEqual(response.status_code, 200)
        events = [line[6:] for line in response.text.splitlines() if line.startswith("data: ")]
        payloads = [__import__("json").loads(event) for event in events]
        agents = [item["agent"] for item in payloads if item["type"] == "progress"]
        self.assertEqual(
            agents,
            ["intent_agent", "order_agent", "response_agent"],
        )
        self.assertEqual(payloads[-1]["type"], "answer")

    def test_chat_history_is_scoped_to_signed_in_user(self):
        source = {
            "title": "Shipping",
            "content": "Standard shipping usually takes 3-5 business days.",
            "source": "policy database/shipping",
            "topic": "shipping",
            "page": 0,
            "score": 0.8,
            "retrieval_ms": 2.0,
        }
        with patch("app.agents.policy_agent.retrieve_policies", return_value=[source]):
            created = self.client.post(
                "/chat",
                headers=self.headers,
                json={"message": "What is your shipping policy?"},
            )
        self.assertEqual(created.status_code, 200)
        response = self.client.get("/chat/history", headers=self.headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()["messages"]), 1)

        admin_login = self.client.post(
            "/auth/login",
            json={"email": "admin@retail.test", "password": "Admin123!"},
        )
        admin_headers = {
            "Authorization": f"Bearer {admin_login.json()['access_token']}"
        }
        admin_history = self.client.get("/chat/history", headers=admin_headers)
        self.assertEqual(admin_history.json()["messages"], [])


if __name__ == "__main__":
    unittest.main()
