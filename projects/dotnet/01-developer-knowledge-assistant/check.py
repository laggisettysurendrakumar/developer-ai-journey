"""Exercise the ASP.NET entry point with the shared Python cases (no model needed)."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from threading import Thread
import time
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

here = Path(__file__).resolve().parent
cases = json.loads((here / "../../python/01-developer-knowledge-assistant/evals/cases.json").read_text())
dll = here / "bin/Release/net10.0/KnowledgeAssistant.dll"


@contextmanager
def server(model=None):
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp) / "app.log"
        env = os.environ.copy()
        env.pop("RAG_OLLAMA_MODEL", None)
        if model:
            env["RAG_OLLAMA_MODEL"] = model
        env["LabPort"] = "0"
        with log.open("w") as stream, subprocess.Popen(
            ["dotnet", str(dll)], env=env, stdout=stream, stderr=subprocess.STDOUT,
        ) as process:
            try:
                deadline = time.monotonic() + 15
                while time.monotonic() < deadline and process.poll() is None:
                    if m := re.search(r"^LAB_URL (http://127\.0\.0\.1:[0-9]+)$", log.read_text(), re.MULTILINE):
                        yield m[1]
                        break
                    time.sleep(0.1)
                else:
                    raise AssertionError("server did not start")
            except Exception:
                print(log.read_text())
                raise
            finally:
                if process.poll() is None:
                    process.terminate()
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        process.kill()
                        process.wait()


http = build_opener(ProxyHandler({}))


def ask(origin, body):
    req = Request(origin + "/ask", json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        reply = http.open(req, timeout=3)
    except HTTPError as error:
        reply = error
    with reply:
        return reply.status, json.load(reply)


with server() as origin:
    for case in cases:
        status, result = ask(origin, {"question": case["question"], "role": case["role"]})
        expected = [case["source"]] if case["source"] else []
        assert status == 200 and result["status"] == case["status"] and result["mode"] == "offline", case
        assert [source["id"] for source in result["sources"]] == expected, (case, result)
        assert case["contains"] in result["answer"], (case, result)
        print(f'PASS {case["id"]}')
    assert ask(origin, {"question": " "})[0] == 400
    assert ask(origin, {"question": "HTTP 502", "role": "unknown"})[0] == 400
    print(f"{len(cases)}/{len(cases)} shared cases passed; invalid input rejected.")

calls = []
state = {"mode": "valid"}

class FakeOllama(BaseHTTPRequestHandler):
    def do_POST(self):
        assert self.path == "/api/chat"
        payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert payload["model"] == "fixture" and payload["stream"] is False
        supplied = json.loads(payload["messages"][-1]["content"])
        calls.append(supplied)
        quote = "HTTP 502 means a gateway received an invalid response from an upstream server."
        result = {"answer": "The upstream response was invalid.", "source_ids": ["http-502"], "evidence": quote}
        if state["mode"] == "invalid-source":
            result["source_ids"] = ["deployment-rollback"]
        elif state["mode"] == "invalid-quote":
            result["evidence"] = "This sentence was never in the passage."
        body = json.dumps({"done": True, "message": {"content": json.dumps(result)}}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

with server("fixture") as origin:
    # Bind the port before sending anything: a running Ollama is never contacted by the test.
    # A deterministic stand-in for the local HTTP protocol; no real model or network account.
    with HTTPServer(("127.0.0.1", 11434), FakeOllama) as mock:
        thread = Thread(target=mock.serve_forever, daemon=True)
        thread.start()
        try:
            _, result = ask(origin, {"question": "Deployment rollback checklist", "role": "learner"})
            assert result["status"] == "unsupported" and not calls
            _, result = ask(origin, {"question": "HTTP 502"})
            assert result["status"] == "answered" and result["mode"] == "local-model"
            assert result["sources"][0]["id"] == "http-502" and result["evidence"] in calls[0]["passage"]
            assert calls[0]["source_id"] == "http-502" and "rollback" not in calls[0]["passage"]
            for mode in ("invalid-source", "invalid-quote"):
                state["mode"] = mode
                _, result = ask(origin, {"question": "HTTP 502"})
                assert result["status"] == "unverified" and result["sources"] == []
        finally:
            mock.shutdown()
            thread.join(timeout=3)
    _, result = ask(origin, {"question": "HTTP 502"})
    assert result["status"] == "model_unavailable" and result["sources"] == []
    print("PASS local-model protocol, missing service, restricted evidence, and rejected citation/quote.")
