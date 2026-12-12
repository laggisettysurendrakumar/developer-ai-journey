# 06 — Vector Indexes and Storage Backends

## Start here: Pick storage that fits the search problem

A vector index helps find nearby vectors without scanning every passage for every question. The database or store also needs a way to return the passage, citation, version, and permission metadata. For a tiny teaching corpus, start with an exact scan. Consider a dedicated vector store or a database extension when data size, filtering, latency, or operational needs justify it.

### Follow a worked example

Imagine a record with chunk ID `runbook-502-p1`, source version `v3`, tenant `training-a`, text, and an embedding. Match the tenant and access rules as part of retrieval, then rank eligible passages. An approximate index can trade some missed neighbors for speed; compare it with an exact search on a small labeled set before deciding whether the trade is worth it.

### Try it yourself

On paper, compare two eligible chunks with distances 0.05 and 0.30. A separate tenant has a closer chunk at distance 0.01. If lower is better, which results are allowed and which is first?

**Expected result:** Only the two eligible chunks may appear, ordered 0.05 then 0.30. The other tenant's record isn't allowed just because it is closer. In a real store, verify how filtering and approximate retrieval interact, including whether a small candidate set starves the allowed results.

## Connect this lesson to code

The starter deliberately uses local files, not a vector database. Trace what a storage adapter would replace.

- [Python project](../../projects/python/01-developer-knowledge-assistant/README.md)
- [.NET project: Trace the request](../../projects/dotnet/01-developer-knowledge-assistant/README.md#trace-the-request)

## Reference notes

The sections below give the implementation details once the example makes sense.

## Why store vectors?

A vector index stores embeddings and supports similarity retrieval. In a RAG system, it also needs to store or reference the original chunk text and metadata so the application can retrieve useful evidence after finding a similar vector.

A vector database is one possible storage option. Depending on scale and requirements, the application may use a dedicated vector database, a relational database with vector support, a search engine, or a managed retrieval service.

## 1. What belongs in a vector record?

Typical fields:
- unique chunk ID,
- vector,
- chunk text or content reference,
- document ID,
- source URI,
- title and heading,
- document version,
- access-control metadata,
- embedding model and index version.

Avoid placing secrets or unnecessary personal information in metadata.

## 2. Index concepts

Vector databases may support:
- exact or approximate nearest-neighbour search,
- configurable similarity metrics,
- metadata filters,
- namespaces or collections,
- update and delete operations,
- index parameters that trade recall for speed.

Approximate nearest-neighbour indexes are designed to search large vector collections efficiently, but they may trade exactness for performance. Evaluate recall and latency with your own workload.

## 3. Metadata filters

A query may need to filter by product, version, environment, tenant, department, or document classification. Where access restrictions apply, the backend should apply them as part of the trusted retrieval operation—not after restricted text is sent to the model.

Do not assume that metadata filtering is automatically secure. Test cross-user and cross-tenant access explicitly.

## 4. Storage options

| Option | When it may fit | Considerations |
|---|---|---|
| Local in-memory index | Learning and small tests | Data disappears on restart |
| Local persistent vector store | Prototypes and local apps | File durability, backups, access control |
| Relational DB with vector support | Existing data platform | Extension/version and query capabilities |
| Dedicated vector database | Large or specialised search workloads | Operations, cost, tenancy, backups |
| Managed retrieval/file search | Faster provider-managed implementation | Provider feature limits, data handling, portability |

## 5. Operational questions

Before choosing storage, answer:
- How many chunks are expected?
- How frequently do documents change?
- What is the query rate and latency target?
- Are there multiple tenants?
- Which filters must be enforced?
- How are backups, deletion, and restore handled?
- How will an embedding migration be completed?

## Practice exercise

Compare a local prototype store with one persistent backend for a synthetic documentation collection. Define the record schema, metadata filters, update/delete process, backup needs, and expected query workload. Do not choose a database based only on popularity.

## Self-check

1. Why store metadata with vectors?
2. What is approximate nearest-neighbour search?
3. How can metadata filters affect retrieval?
4. Why must permission filters be tested?
5. Which operational factors influence vector-store selection?

## Further reading

- [Vector database course](../vector-databases/README.md)
- [OpenAI embeddings](https://platform.openai.com/docs/guides/embeddings)
