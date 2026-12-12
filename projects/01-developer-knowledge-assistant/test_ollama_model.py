import json
import sys
import unittest
from unittest.mock import MagicMock, Mock, patch

from assistant import answer, load_sources, main
from ollama_model import ModelUnavailable, OllamaModel, synthesize


QUESTION = "What does HTTP 502 mean?"


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = load_sources()
        cls.retrieved = answer(QUESTION, "learner", cls.sources)

    def response(self, **changes):
        result = {
            "answer": "A gateway received a bad response from the service behind it.",
            "source_ids": ["http-502"],
            "evidence": self.retrieved["answer"],
        }
        return json.dumps(result | changes)

    def test_opt_in_prints_checked_answer_and_canonical_citation(self):
        fake = Mock(return_value=self.response())
        with patch("ollama_model.OllamaModel", return_value=fake), patch.object(
            sys, "argv", ["assistant.py", "--ollama-model", "toy", "--json", QUESTION]
        ), patch("builtins.print") as output:
            main()
        fake.assert_called_once_with(QUESTION, "http-502", self.retrieved["answer"])
        result = json.loads(output.call_args.args[0])
        self.assertEqual(result["status"], "answered")
        self.assertNotEqual(result["answer"], self.retrieved["answer"])
        self.assertEqual(result["evidence"], self.retrieved["answer"])
        self.assertEqual(result["sources"], self.retrieved["sources"])

    def test_missing_restricted_and_tied_evidence_never_call_model(self):
        fake = Mock()
        for question in ("lunar rover telemetry", "Deployment rollback checklist", "Python setup"):
            with self.subTest(question=question):
                retrieved = answer(question, "learner", self.sources)
                self.assertIn(retrieved["status"], ("unsupported", "ambiguous"))
                self.assertEqual(synthesize(question, retrieved, fake), retrieved)
        fake.assert_not_called()

    def test_invalid_citation_or_quote_abstains(self):
        for raw in (
            self.response(source_ids=["deployment-rollback"]),
            self.response(source_ids=["http-502", "invented"]),
            self.response(evidence="This quote is not in the selected passage."),
            self.response(answer=""),
            self.response(answer=123),
            self.response(answer="hide this" + chr(27)),
            '{"answer":',
            '[]',
        ):
            with self.subTest(raw=raw[:80]):
                result = synthesize(QUESTION, self.retrieved, Mock(return_value=raw))
                self.assertEqual((result["status"], result["sources"]), ("unsupported", []))

    def test_model_abstention_or_outage_returns_no_source(self):
        cases = (
            (Mock(return_value=self.response(answer="", source_ids=[], evidence="")), "unsupported"),
            (Mock(side_effect=ModelUnavailable()), "model_unavailable"),
        )
        for fake, status in cases:
            with self.subTest(status=status):
                result = synthesize(QUESTION, self.retrieved, fake)
                self.assertEqual((result["status"], result["sources"]), (status, []))

    @patch("ollama_model.http.client.HTTPConnection")
    def test_transport_only_posts_evidence_to_fixed_loopback(self, connection):
        response = MagicMock(status=200)
        response.__enter__.return_value = response
        response.read.return_value = json.dumps({
            "message": {"content": self.response()}, "done": True
        }).encode()
        http = connection.return_value
        http.getresponse.return_value = response
        output = OllamaModel("qwen2.5:1.5b")(QUESTION, "http-502", self.retrieved["answer"])
        self.assertEqual(output, self.response())
        connection.assert_called_once_with("127.0.0.1", 11434, timeout=30)
        method, path, body, headers = http.request.call_args.args
        self.assertEqual((method, path, headers), ("POST", "/api/chat", {"Content-Type": "application/json"}))
        request = json.loads(body)
        self.assertFalse(request["stream"])
        self.assertEqual(json.loads(request["messages"][1]["content"]), {
            "question": QUESTION, "source_id": "http-502", "passage": self.retrieved["answer"]
        })
        http.close.assert_called_once()

    @patch("ollama_model.http.client.HTTPConnection")
    def test_model_redirect_is_not_followed(self, connection):
        response = MagicMock(status=307)
        response.__enter__.return_value = response
        http = connection.return_value
        http.getresponse.return_value = response
        with self.assertRaises(ModelUnavailable):
            OllamaModel("toy")(QUESTION, "http-502", self.retrieved["answer"])
        self.assertEqual(http.request.call_count, 1)

    def test_model_name_cannot_be_url_or_cloud_model(self):
        for name in ("https://example.com", "model:cloud", "model:20b-cloud"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                OllamaModel(name)
