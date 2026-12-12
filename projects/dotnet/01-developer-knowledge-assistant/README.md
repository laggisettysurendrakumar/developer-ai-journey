# Developer Knowledge Assistant in ASP.NET Core

Build the same learning project as the [Python version](../../python/01-developer-knowledge-assistant/README.md), but explore it as a real local C# web API. If you already know .NET, there's no need to learn Python to run the app. Both versions share the same synthetic Markdown files and labeled evaluation cases.

## 1. Start without any model

Install the .NET 10 SDK. From the repository root:

```bash
dotnet run --project projects/dotnet/01-developer-knowledge-assistant/KnowledgeAssistant.csproj -- --LabPort=5080
```

This listens on the loopback address only. Leave that terminal open. In a second terminal run this with Bash (or use `curl.exe` or an HTTP client with equivalent JSON on Windows):

```bash
curl --noproxy '*' -sS -H 'Content-Type: application/json' \
  -d '{"question":"What does HTTP 502 mean?","role":"learner"}' \
  http://127.0.0.1:5080/ask
```

Expect `status: "answered"`, `mode: "offline"`, the quoted passage, and one citation with ID `http-502`. Try “Deployment rollback checklist” as `learner`: expect `unsupported` and an empty source list. As `maintainer`, expect a citation for the fictional rollback document. These roles are switchable teaching fixtures, **not** authentication or real private data.

## 2. Trace the request

1. [Program.cs](Program.cs) binds a small local endpoint and rejects empty or invalid input.
2. [Knowledge.cs](Knowledge.cs) loads only the sample documents, filters by the demo role before scoring, uses the same word overlap rules as Python, and abstains for weak or tied evidence.
3. The offline response quotes the selected passage and adds its citation. This is a baseline, not generated RAG. The project file copies the [shared sample knowledge](../../python/01-developer-knowledge-assistant/knowledge/manifest.json) when it builds.

## 3. Optional: add local model synthesis

Install [Ollama](https://docs.ollama.com/) separately. Start the service with [cloud features disabled](https://docs.ollama.com/faq#how-do-i-disable-ollama-s-cloud-features) (in Bash, use `OLLAMA_NO_CLOUD=1 ollama serve` if it is not already running), download a local model you can run on your hardware, and use its exact installed name. The download needs internet access and disk space. No model is started or downloaded by this project. From the repo root, with Bash:

```bash
RAG_OLLAMA_MODEL=YOUR_INSTALLED_MODEL dotnet run --project projects/dotnet/01-developer-knowledge-assistant/KnowledgeAssistant.csproj -- --LabPort=5080
```

Stop the earlier offline process first. Repeat the same HTTP request. If the local model follows the format, expect `mode: "local-model"`, reworded text, and the same verified source ID. [Synthesis.cs](Synthesis.cs) talks only to Ollama on loopback, passes only the already-selected allowed passage, and refuses a result without its matching citation and an exact supporting quote. It doesn't call the model for missing or ambiguous evidence. Invalid shape, timeout or service unavailability yields no generated answer. A valid citation ID doesn't prove every generated claim; read the source. This still uses lexical retrieval, not embeddings or production authorization.

## 4. Test the baseline

Stop any Ollama service before running the integration check so its test fixture can own loopback port 11434. With Python 3.11+ available, run from the repo root:

```bash
dotnet build projects/dotnet/01-developer-knowledge-assistant/KnowledgeAssistant.csproj -c Release
python projects/dotnet/01-developer-knowledge-assistant/check.py
```

Expect all nine shared cases and the invalid-input checks to pass. The script starts its own process on a free loopback port; it doesn't need Ollama. The app itself doesn't require Python. The scripted model check uses a tiny fake Ollama endpoint to validate the protocol and rejection behavior; it does not run a real model. For the retrieval-to-generation walkthrough see [RAG fundamentals](../../../study-materials/rag/01-rag-fundamentals-and-when-to-use-rag.md).
