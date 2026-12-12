# 07 — Retrieval, Similarity Search, and Query Design

## Start here: Search for evidence, not just a high score

Retrieval finds candidate passages. **Top-k** is how many you keep; a score rule stops low-quality candidates from being treated as evidence. They do different jobs: top-k controls how much you inspect, while relevance checks decide whether any answer is supported. Treat a score rule as something to evaluate, not a universal constant.

### Follow a worked example

A toy search returns a 502 runbook at 0.84, a 504 page at 0.55, and Python setup at 0.12. With top-2 and a made-up minimum of 0.70, only the 502 runbook qualifies. A rewrite like “gateway error” could remove the very detail that distinguishes 502 from 504, so keep the original identifier.

### Try it yourself

Set the same toy minimum to 0.90. Does top-2 force the system to pass two documents? Then ask `HTTP 502` using the [offline lab](../../projects/python/01-developer-knowledge-assistant/README.md) and compare the kind of evidence it returns.

**Expected result:** The toy search should pass **zero** documents and abstain. The offline lab should cite `http-502`, but it uses word overlap, not the toy scores. The point is to keep a separate “not enough evidence” decision.

## Connect this lesson to code

Ask the same question in each language and compare the selected source.

- [Python project](../../projects/python/01-developer-knowledge-assistant/README.md)
- [.NET project: Start without any model](../../projects/dotnet/01-developer-knowledge-assistant/README.md#start-without-any-model)

## Reference notes

The sections below give the implementation details once the example makes sense.

## Retrieval is the search stage

Retrieval finds candidate chunks that may contain evidence for a question. The quality of this stage strongly influences the answer. A language model cannot reliably answer from evidence that the retriever never found.

## 1. Top-k retrieval

The application typically requests the top k candidates according to a similarity or search score. A very small k may omit evidence; a very large k may add irrelevant context and increase cost.

Choose k using an evaluation set. It is a tunable parameter, not a universal constant.

## 2. Similarity threshold

A threshold can exclude weak matches, but scores depend on the model, metric, and database. Do not copy a threshold from another project without testing. A similarity score is not a calibrated probability that the answer is correct.

## 3. Query formulation

Users may ask vague questions, use abbreviations, or describe symptoms rather than the exact terms in a document. Query processing may include:
- normalisation,
- spelling correction,
- acronym expansion,
- query rewriting,
- decomposition into multiple sub-questions.

Keep the original question available and evaluate whether rewriting improves retrieval without changing its meaning.

## 4. Retrieval example — conceptual pseudocode

```python
def retrieve(query: str, user_context, vector_store, limit: int = 5):
    if not query.strip():
        raise ValueError("Question cannot be empty")
    if not 1 <= limit <= 10:
        raise ValueError("Limit must be between 1 and 10")

    # The store adapter must apply permission filters as part
    # of the trusted query, not after exposing restricted chunks.
    return vector_store.search(
        query=query,
        filters=user_context.allowed_filters,
        limit=limit,
    )
```

This is interface-oriented pseudocode; `vector_store.search` and `user_context` must be implemented by the chosen stack. The example highlights validation and permission-filter placement, not a specific vendor API.

## 5. Retrieval failure cases

- relevant document was not ingested,
- parser lost the important content,
- chunk boundary separated the fact from its context,
- query embedding is incompatible,
- similarity metric or index is unsuitable,
- metadata filter excluded the right document,
- top-k or threshold is poorly tuned,
- user terminology differs from document terminology.

Diagnose which stage failed before changing the prompt.

## Practice exercise

Create ten synthetic questions for your document set. For each question, record the expected source chunks, top-k results, ranking, and whether the evidence is sufficient. Identify at least three retrieval failures and their likely upstream cause.

## Self-check

1. What does top-k mean?
2. Why is a similarity score not answer confidence?
3. When might query rewriting help?
4. What are common causes of missing evidence?
5. Why should filters be applied inside a trusted search operation?

## Further reading

- [OpenAI embeddings guide](https://platform.openai.com/docs/guides/embeddings)
