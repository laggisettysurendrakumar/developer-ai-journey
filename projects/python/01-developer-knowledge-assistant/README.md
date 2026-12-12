# Lab 1: Build a Developer Knowledge Assistant

This beginner lab shows the retrieval part of a [knowledge assistant](../../../study-materials/rag/14-capstone-developer-knowledge-assistant-rag.md). It finds a passage in approved sample documentation, quotes it exactly, and cites the source. If evidence is weak or tied, it says so instead of inventing an answer. **This is an extractive baseline, not an LLM or a full RAG application.** The default command uses only the Python standard library and makes no network calls. An optional final step adds local model synthesis.

## 1. Run your first question

Install Python 3.11 or newer. From the repository root:

```bash
cd projects/python/01-developer-knowledge-assistant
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

## 4. Optional: turn the retrieved passage into a model answer

You don't need a model to finish the first three steps or run the tests. To try this extension, install [Ollama](https://docs.ollama.com/), run its local service with [cloud features disabled](https://docs.ollama.com/faq#how-do-i-disable-ollama-s-cloud-features) (`OLLAMA_NO_CLOUD=1 ollama serve` in Bash if it isn't already running), and download a small model that your machine can run. The download requires internet access and disk space; the lab sends questions only to the fixed loopback service and does not use an API key or buy credits. Use a model installed on your machine, not a cloud model.

```bash
ollama pull qwen2.5:1.5b
python assistant.py --ollama-model qwen2.5:1.5b --json "What does HTTP 502 mean?"
```

1. **Retrieve as before.** `assistant.py` runs the same permission check and keyword scoring. Missing or tied evidence never reaches Ollama.
2. **Send only what was selected.** [The adapter](ollama_model.py) sends the question, the single allowed paragraph and its source ID to the local `/api/chat` endpoint. It asks for an answer, one citation ID, and an exact supporting quote.
3. **Check the reply before printing it.** The app checks the JSON, rejects every ID except the selected one, and looks for the quote in that exact paragraph. The app resolves the title and path from its own manifest rather than trusting the model. For an outage, an invalid reply or model abstention, it prints no generated answer and returns no sources.
4. **Compare both modes.** Run the same question without the flag. The default quotes the original text; the model can rephrase it and reports the verified quote separately. Try the unsupported lunar-rover example again: it should still abstain, even if Ollama is running.

If Ollama is not running or the model isn't installed, expect `model_unavailable`. Retry after checking `ollama list` and the local service, or omit the flag to read the original passage. Small models can decline or fail the quote check; the output is not guaranteed to match across models. The [adapter tests](test_ollama_model.py) use a fake model or fake HTTP connection and don't require a download.

## 5. What this doesn't prove

A valid source ID and an exact quote do **not** prove that the generated answer follows from the quote. The model can attach real evidence to a wrong claim. Read the citation and verify important claims yourself. The local service is trusted for this lab; don't point sensitive work at a misconfigured or unverified service. This is a public sample corpus and simulated roles, not authentication, a production knowledge store, or a defense against malicious uploaded documents. Try a synonym-heavy question to see where exact-word retrieval still struggles.
