# 07 — Embeddings and Semantic Representations

## Start here: Predict what search finds before installing anything

An embedding represents a piece of text with a list of numbers. Nearby vectors can represent related meanings even when the text uses different words. That helps when somebody says “bad reply from the backend” and the documentation says “invalid upstream response.” An embedding is not an answer or a truth score.

### Worked example

Use these made-up two-number vectors for a hand calculation, not actual model output. The query is `(1, 0)`. The passage about 502 is `(0.8, 0.6)`, the passage about timeouts is `(0.6, 0.8)`, and the Python setup passage is `(0, 1)`. All four vectors have length 1, so their cosine similarity to the query is simply their first number: **0.8, 0.6, 0.0**. Search starts with the 502 passage, but its actual content still has to support the answer.

### Try it yourself

Hide the 502 passage and rank the two remaining ones. Then look at the [no-key assistant](../../projects/python/01-developer-knowledge-assistant/README.md) for contrast: it matches words instead of comparing embeddings. Would a result that ranks first necessarily be good enough to answer?

**Expected result:** The timeout passage now ranks first at 0.6. That does **not** make it evidence for a 502 answer. In a real app, evaluate relevant results and abstention; do not transfer these invented scores to a real model or mix query and document embeddings from incompatible versions.

## Reference notes

Read the details below after you can explain the example in your own words.

## What is an embedding?

An embedding is a numeric vector representing content in a way that captures aspects of its meaning or features. Text that is semantically related may have vectors that are close under a chosen similarity measure.

Embeddings are useful for semantic search, clustering, recommendation, duplicate detection, and retrieval-augmented generation.

## 1. Text to vector

Conceptually:

```text
"How do I restart an API?"
          |
          v
     Embedding model
          |
          v
[0.12, -0.08, 0.44, ...]
```

The actual vector dimension and values depend on the model. You should not invent vectors or compare embeddings from unrelated models.

## 2. Similarity

A vector database or search service can compare vectors using measures such as cosine similarity, dot product, or Euclidean distance, depending on the model and index configuration.

A similarity score indicates closeness according to that method. It is not a probability that the content is correct.

## 3. Model compatibility

Use compatible embedding models for documents and queries. Changing embedding model or dimensions often requires re-embedding documents and rebuilding the relevant index. Check model documentation for dimensions, input limits, and normalisation expectations.

## 4. Embeddings are not a complete search system

A useful search application also needs:
- Document IDs and metadata.
- Access filters.
- Updates and deletion.
- Keyword search where exact terms matter.
- Ranking and relevance evaluation.
- Source references.
- Handling for no-result queries.

Read the dedicated vector database and RAG tracks for indexing, retrieval, chunking, and hybrid search design.

## Practice exercise

Create a small set of synthetic support questions and answers. Use an approved embedding model to embed them, retrieve nearest neighbours for sample questions, and manually evaluate whether the top results are relevant. Do not interpret vector distance as a truth score.

## Self-check

- What is an embedding?
- Why can semantically related text have close vectors?
- Why is similarity not the same as correctness?
- Why must document and query embeddings be compatible?
- What additional metadata does a search application need?

## Official references

- OpenAI embeddings: https://platform.openai.com/docs/guides/embeddings
- Vector databases track: ../vector-databases/README.md
- RAG track: ../rag/README.md
