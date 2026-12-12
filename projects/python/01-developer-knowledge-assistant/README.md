# Lab 1: Build an offline Developer Knowledge Assistant

This beginner lab shows the retrieval part of a [knowledge assistant](../../../study-materials/rag/14-capstone-developer-knowledge-assistant-rag.md). It finds a passage in approved sample documentation, quotes it exactly, and cites the source. If evidence is weak or tied, it says so instead of inventing an answer. **This is an extractive baseline, not an LLM or a full RAG application.** It uses no packages outside the Python standard library and makes no network calls.

## 1. Run your first question

Install Python 3.11 or newer. From the repository root:

```bash
cd projects/01-developer-knowledge-assistant
python assistant.py "What does HTTP 502 mean?"
python assistant.py "How do I configure lunar rover telemetry?"
```

The first command quotes the sample HTTP 502 runbook and shows `knowledge/http-502.md` as its source. The second prints that it doesn't have enough matching evidence. Use `python3` or `py -3` if your system doesn't use `python`.

## 2. Understand how a question becomes an answer

1. **Load the docs.** [The manifest](knowledge/manifest.json) sets which demo roles may see each source. The app reads a title and paragraphs from each Markdown file.
2. **Choose allowed sources first.** A learner never gets a restricted document as a scoring candidate. Choosing a CLI role only demonstrates the rule, not real authentication. All sample source files are publicly readable in this repository.
3. **Compare words.** Lowercase words, drop common filler words, and count distinct overlaps with a paragraph and its title. Require at least two unique matching words and at least half the important query words. These are teaching thresholds, not confidence scores.
4. **Return a passage or abstain.** The result quotes one paragraph and names its source. A top-score tie asks for a more specific question. There is no synthesized text and no tool execution.

To observe the permission rule, compare these two requests in the same folder:

```bash
python assistant.py --role learner "Deployment rollback checklist"
python assistant.py --role maintainer "Deployment rollback checklist"
```

The learner gets no evidence; the maintainer sees a fictional runbook. Don't put real private docs in this public folder.

## 3. Evaluate instead of guessing

```bash
python -m unittest -v
python evaluate.py
```

The [labelled dataset](evals/cases.json) checks the exact cited source, one required phrase, and behavior for restricted, missing, or ambiguous evidence. Expect `9/9 cases passed.` Before changing a matching rule, add an example that captures what you expect; run the old and new versions and inspect any differences. Passing nine small cases is a regression check, not a quality score for real documentation.

## 4. What to build next

Try a synonym-heavy question and see why exact-word matching struggles. Preserve the same permission filter and evaluation dataset when you experiment with ranking or embeddings. A later model integration can add answer synthesis, but it should be optional, validate citations, and never be required for these offline checks. This lab does not provide identity verification, multi-user data isolation, a production knowledge store, or a real cloud deployment.
