"""An offline, extractive knowledge assistant for a fixed synthetic corpus."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROLE_NAMES = frozenset({"learner", "maintainer"})
STOP = frozenset("a an and are as at can could do does for from how i in is it me of on or should tell that the to use was what when where which who why with would you your".split())
MIN_SHARED = 2
MIN_COVERAGE = 0.5
MAX_QUESTION = 400


@dataclass(frozen=True)
class Source:
    id: str
    title: str
    roles: frozenset[str]
    paragraphs: tuple[str, ...]


def terms(text):
    return set(re.findall(r"[a-z0-9]+", text.lower(), re.ASCII)) - STOP


def load_sources(directory=HERE / "knowledge"):
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    result = []
    seen = set()
    for item in manifest:
        id = item["id"]
        roles = frozenset(item["roles"])
        if not re.fullmatch(r"[a-z0-9-]+", id) or id in seen or not roles or not roles <= ROLE_NAMES:
            raise ValueError("Invalid source ID or access policy")
        seen.add(id)
        # The corpus is repository-owned sample data, not arbitrary user uploads.
        markdown = (directory / f"{id}.md").read_text(encoding="utf-8")
        heading, separator, body = markdown.partition("\n")
        if not separator or not heading.startswith("# ") or not body.strip():
            raise ValueError(f"Expected a title and body for source {id}")
        paragraphs = tuple(" ".join(part.split()) for part in body.strip().split("\n\n") if part.strip())
        result.append(Source(id, heading[2:], roles, paragraphs))
    return tuple(result)


def answer(question, role, sources):
    if role not in ROLE_NAMES:
        raise ValueError("Unknown demo role")
    question = question.strip()
    if not question or len(question) > MAX_QUESTION:
        raise ValueError(f"Question must have 1 to {MAX_QUESTION} characters")
    query = terms(question)
    no_answer = {"status": "unsupported", "answer": "I don't have enough matching evidence in the sample docs.", "sources": []}
    if len(query) < MIN_SHARED:
        return no_answer

    matches = []
    for source in sources:
        # Permission filtering happens before even computing a candidate score.
        if role not in source.roles:
            continue
        for paragraph in source.paragraphs:
            shared = len(query & terms(source.title + " " + paragraph))
            if shared >= MIN_SHARED and shared / len(query) >= MIN_COVERAGE:
                matches.append((shared, source, paragraph))
    if not matches:
        return no_answer
    matches.sort(key=lambda match: (-match[0], match[1].id, match[2]))
    score, source, paragraph = matches[0]
    # Equal-strength evidence from different passages needs a narrower question.
    if len(matches) > 1 and matches[1][0] == score:
        return {"status": "ambiguous", "answer": "More than one passage matches. Can you ask a more specific question?", "sources": []}
    return {
        "status": "answered",
        "answer": paragraph,
        "sources": [{"id": source.id, "title": source.title, "path": f"knowledge/{source.id}.md"}],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=sorted(ROLE_NAMES), default="learner", help="Synthetic role; not authentication.")
    parser.add_argument("--json", action="store_true", help="Print the structured result.")
    parser.add_argument("--ollama-model", metavar="NAME", help="Optionally synthesize with an installed local Ollama model.")
    parser.add_argument("question")
    args = parser.parse_args()
    try:
        result = answer(args.question, args.role, load_sources())
        if args.ollama_model is not None:
            from ollama_model import OllamaModel, synthesize

            result = synthesize(args.question, result, OllamaModel(args.ollama_model))
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(result["answer"])
        if "evidence" in result:
            print(f'Evidence: "{result["evidence"]}"')
        for source in result["sources"]:
            print(f'Source: {source["title"]} ({source["path"]})')


if __name__ == "__main__":
    main()
