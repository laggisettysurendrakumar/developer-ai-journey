import json
from pathlib import Path
import subprocess
import sys
import unittest

from assistant import HERE, Source, answer, load_sources


class AssistantTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = load_sources()

    def test_cited_answer_is_exactly_an_allowed_paragraph(self):
        result = answer("Python virtual environment", "learner", self.sources)
        self.assertEqual(result["status"], "answered")
        self.assertEqual(len(result["sources"]), 1)
        citation = result["sources"][0]
        document = next(source for source in self.sources if source.id == citation["id"])
        self.assertIn("learner", document.roles)
        self.assertIn(result["answer"], document.paragraphs)
        self.assertTrue((HERE / citation["path"]).is_file())

    def test_restricted_documents_do_not_affect_results(self):
        question = "deployment rollback checklist"
        hidden = Source("hidden", "Deployment rollback checklist", frozenset({"maintainer"}), ("Private toy text.",))
        visible = tuple(source for source in self.sources if "learner" in source.roles)
        result = answer(question, "learner", visible + (hidden,))
        self.assertEqual(result, answer(question, "learner", visible))
        self.assertEqual(result["status"], "unsupported")
        self.assertEqual(result["sources"], [])

    def test_invalid_input_is_rejected(self):
        for question, role in [(" ", "learner"), ("a"*401, "learner"), ("Python setup", "unknown")]:
            with self.subTest(question=question[:20], role=role), self.assertRaises(ValueError):
                answer(question, role, self.sources)

    def test_cli_runs_from_another_directory(self):
        process = subprocess.run(
            [sys.executable, str(HERE / "assistant.py"), "--json", "HTTP 502"],
            check=True, capture_output=True, text=True, encoding="utf-8", cwd=Path(HERE).parent, timeout=5,
        )
        self.assertEqual(json.loads(process.stdout)["sources"][0]["id"], "http-502")
