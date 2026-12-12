# 04 — Chunking Strategies and Metadata Design

## Start here: Choose a passage that can stand on its own

A chunk is the unit you retrieve, not just a fixed slice of text. An excellent search result is still hard to use if it starts in the middle of an instruction or loses its heading. Start with paragraph- or heading-based chunks for well-structured docs. Add overlap only if evaluation shows useful context is lost at the boundaries.

### Follow a worked example

Suppose one paragraph explains HTTP 502 and the next describes a separate timeout policy. Combining them can make the model confuse two different fixes. Splitting the 502 paragraph after “Check the logs for the same” loses the most important detail: “request.” Keep the complete 502 instruction under its heading, give it a chunk ID such as `http-502#first-check`, and store its source link separately.

### Try it yourself

Plan chunks for: A) “502: compare gateway and upstream logs for the same request.” B) “504: measure upstream response time against the gateway timeout.” C) “502: use the request ID to match both log entries.” Which records should a 502 question be able to retrieve?

**Expected result:** A and C need to stay discoverable under the 502 topic, ideally as one coherent passage or linked sibling chunks. B is a separate 504 passage; retrieve it only if the question needs it. Keeping all three in one unlabeled chunk hides that distinction.

## Connect this lesson to code

Compare the paragraph boundaries used by these small implementations; the production chunking exercise is in this lesson.

- [Python project](../../projects/python/01-developer-knowledge-assistant/README.md)
- [.NET project: Trace the request](../../projects/dotnet/01-developer-knowledge-assistant/README.md#trace-the-request)

## Reference notes

The sections below give the implementation details once the example makes sense.

## What is a chunk?

A chunk is a piece of a larger document that can be retrieved independently. Chunking controls what the retriever can find and what context the model receives. Poor chunking can split definitions from explanations or combine unrelated topics.

## 1. Common chunking strategies

| Strategy | How it works | Useful for |
|---|---|---|
| Fixed character/token window | Split at a configured size | Quick baseline |
| Sentence-based | Split near sentence boundaries | Prose |
| Paragraph-based | Keep paragraphs together | Articles and guides |
| Heading-aware | Split by document sections | Technical docs |
| Recursive | Try larger separators before smaller ones | Mixed text |
| Semantic | Split when topic meaning changes | Long narrative documents |
| Structure-aware | Respect code, tables, pages, or records | Source code and manuals |

There is no universal best chunk size. Measure with your own documents and questions.

## 2. Chunk size trade-offs

Small chunks improve precision for a precise detail but may lose surrounding explanation. Large chunks preserve context but may include irrelevant content, use more tokens, and reduce precision.

## 3. Overlap

Overlap repeats some text between adjacent chunks so a boundary does not cut a useful sentence or concept in half. Too much overlap creates duplicate results, wastes storage, and makes the same fact appear multiple times.

Start with a simple baseline, then tune chunk size and overlap using a retrieval evaluation dataset.

## 4. Preserve parent and heading relationships

A useful chunk can contain chunk ID, document ID, heading path, page/section, source URI, content hash, version, and access metadata. Consider storing a parent document or section reference so the application can fetch more context when a small chunk is retrieved.

## 5. Example: a basic overlap chunker

```python
def split_with_overlap(text: str, size: int = 500, overlap: int = 80) -> list[str]:
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("Require size > 0 and 0 <= overlap < size")

    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap
    return chunks
```

This is a teaching example based on Python character positions, not tokens. It can split words and code blocks. A production chunker should prefer document structure and use a tokenizer when model token limits matter.

## 6. Chunking for code and tables

For source code, preserve class/function boundaries and enough imports or surrounding context to explain dependencies. For tables, repeat column headers when splitting rows. A chunk containing values without their column names may be meaningless.

## Practice exercise

Take a synthetic ASP.NET Core deployment guide. Split it with fixed windows and with headings. Create ten questions and compare whether the retrieved chunks contain enough context to answer each question. Record the effect of changing size and overlap.

## Self-check

1. What is chunking and why is it needed?
2. What can go wrong with chunks that are too small?
3. What can go wrong with chunks that are too large?
4. Why does overlap have a storage and duplication cost?
5. Why should code and tables be chunked differently from prose?

## Further reading

- [OpenAI embeddings guide](https://platform.openai.com/docs/guides/embeddings)
