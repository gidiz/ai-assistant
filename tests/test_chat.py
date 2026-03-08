import os
import unittest
from unittest import mock

from fastapi.testclient import TestClient

import main


class TestChatEndpoint(unittest.TestCase):
    def setUp(self) -> None:
        os.environ["AI_PROVIDER"] = "fake"
        os.environ.pop("OPENAI_API_KEY", None)

        self.client = TestClient(main.app)

    def test_chat_single_message_returns_fake_reply(self):
        resp = self.client.post("/chat", json={"message": "hello"})
        self.assertEqual(resp.status_code, 200)

        data = resp.json()
        self.assertEqual(data["provider"], "fake")
        self.assertIsNone(data["model"])
        self.assertEqual(data["reply"], "(fake-ai) You said: hello")

        self.assertIn("request_id", data)
        self.assertEqual(len(data["request_id"]), 32)

        self.assertIn("created_at", data)
        self.assertIsInstance(data["created_at"], str)
        self.assertTrue(len(data["created_at"]) > 0)

    def test_chat_messages_list_returns_fake_reply(self):
        resp = self.client.post(
            "/chat",
            json={
                "messages": [
                    {"role": "user", "content": "hi"},
                    {"role": "assistant", "content": "yo"},
                    {"role": "user", "content": "again"},
                ]
            },
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()

        self.assertEqual(data["provider"], "fake")
        self.assertEqual(data["reply"], "(fake-ai) You said: again")

    def test_chat_requires_exactly_one_input_shape(self):
        resp = self.client.post("/chat", json={})
        self.assertEqual(resp.status_code, 422)

        resp = self.client.post(
            "/chat",
            json={"message": "hello", "messages": [{"role": "user", "content": "x"}]},
        )
        self.assertEqual(resp.status_code, 422)

    def test_openai_provider_sends_system_prompt_first(self):
        os.environ["AI_PROVIDER"] = "openai"
        os.environ["OPENAI_API_KEY"] = "test-key"
        os.environ["AI_SYSTEM_PROMPT"] = "SYSTEM: behave"

        captured: dict[str, object] = {}

        def fake_create_chat_completion(**kwargs):
            captured.update(kwargs)
            return ("ok", "mock-model")

        with mock.patch(
            "app.services.chat_service.create_chat_completion",
            side_effect=fake_create_chat_completion,
        ):
            resp = self.client.post("/chat", json={"message": "hello"})

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["provider"], "openai")
        self.assertEqual(data["reply"], "ok")
        self.assertEqual(data["model"], "mock-model")

        sent_messages = captured["messages"]
        self.assertIsInstance(sent_messages, list)
        self.assertGreaterEqual(len(sent_messages), 2)
        self.assertEqual(sent_messages[0]["role"], "system")
        self.assertEqual(sent_messages[0]["content"], "SYSTEM: behave")
        self.assertEqual(sent_messages[1]["role"], "user")
        self.assertEqual(sent_messages[1]["content"], "hello")


if __name__ == "__main__":
    unittest.main()
