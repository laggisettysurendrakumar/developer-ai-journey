"""Exercise the ASP.NET entry point with the shared Python cases (no model needed)."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

here = Path(__file__).resolve().parent
cases = json.loads((here / "../../python/01-developer-knowledge-assistant/evals/cases.json").read_text())
dll = here / "bin/Release/net10.0/KnowledgeAssistant.dll"


@contextmanager
def server():
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp) / "app.log"
        env = os.environ.copy()
        env.pop("RAG_OLLAMA_MODEL", None)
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


with server() as origin:
    http = build_opener(ProxyHandler({}))
    def ask(body):
        req = Request(origin + "/ask", json.dumps(body).encode(), {"Content-Type": "application/json"})
        try:
            reply = http.open(req, timeout=3)
        except HTTPError as error:
            reply = error
        with reply:
            return reply.status, json.load(reply)

    for case in cases:
        status, result = ask({"question": case["question"], "role": case["role"]})
        expected = [case["source"]] if case["source"] else []
        assert status == 200 and result["status"] == case["status"] and result["mode"] == "offline", case
        assert [source["id"] for source in result["sources"]] == expected, (case, result)
        assert case["contains"] in result["answer"], (case, result)
        print(f'PASS {case["id"]}')
    assert ask({"question": " "})[0] == 400
    assert ask({"question": "HTTP 502", "role": "unknown"})[0] == 400
    print(f"{len(cases)}/{len(cases)} shared cases passed; invalid input rejected.")
