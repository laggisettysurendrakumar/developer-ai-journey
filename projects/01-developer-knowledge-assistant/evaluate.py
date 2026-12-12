"""Run the labeled examples and fail if status, exact citations or key text change."""

import json
from assistant import HERE, answer, load_sources


def evaluate():
    cases = json.loads((HERE / "evals" / "cases.json").read_text(encoding="utf-8"))
    if not cases or len({case["id"] for case in cases}) != len(cases):
        raise ValueError("Cases must be nonempty and uniquely named")
    sources = load_sources()
    passed = 0
    for case in cases:
        result = answer(case["question"], case["role"], sources)
        source_ids = [source["id"] for source in result["sources"]]
        expected = [case["source"]] if case["source"] else []
        ok = (result["status"] == case["status"] and source_ids == expected
              and case["contains"] in result["answer"])
        print(f'{"PASS" if ok else "FAIL"} {case["id"]}: {result["status"]} {source_ids}')
        passed += int(ok)
    print(f"{passed}/{len(cases)} cases passed.")
    return passed == len(cases)


if __name__ == "__main__":
    raise SystemExit(0 if evaluate() else 1)
