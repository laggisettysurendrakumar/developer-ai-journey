# Developer AI Journey

Learn to build AI-powered apps by building one yourself. Start with the programming basics if you need them, then make a small assistant that searches sample docs and shows the source of its answer. Later, learn how to add a model, test its answers, connect tools, and deploy it.

## Start here: pick one route

| Where you are now | Your first step | What to do next |
| --- | --- | --- |
| **I'm new to programming.** | Start with the first lesson in [Linux and the terminal](study-materials/linux/README.md). | Follow the [14-day Python path](study-materials/python/README.md), then try the offline assistant below. |
| **I already write code and want to build an AI app.** | Run the [Python knowledge assistant](projects/python/01-developer-knowledge-assistant/README.md). | Use [RAG lesson 1](study-materials/rag/01-rag-fundamentals-and-when-to-use-rag.md) to see why searching the docs before answering helps. |
| **I build apps in C# or .NET.** | Run the [ASP.NET Core knowledge assistant](projects/dotnet/01-developer-knowledge-assistant/README.md). | Follow the [.NET project track](projects/dotnet/README.md) and the same [RAG lessons](study-materials/rag/README.md). You don't need to learn Python first. |

Not sure what to install? See the [setup and prerequisites guide](study-materials/README.md). You can read the lessons in your browser without installing anything. You don't need to finish all 13 courses before building your first project.

## Your first win: ask a question and check the source

The starter app uses sample Markdown files, not company data. **The offline mode needs no API key, paid service, Docker, or cloud account.** Use Python 3.11+ for the Python app, or the .NET 10 SDK for the C# app.

If you already have Git and Python installed, open a terminal and run these commands one at a time:

```bash
git clone https://github.com/laggisettysurendrakumar/developer-ai-journey.git
cd developer-ai-journey
python projects/python/01-developer-knowledge-assistant/assistant.py "What does HTTP 502 mean?"
```

If `python` is not recognised, try `python3` or `py -3`. If you downloaded the repository as a ZIP instead, extract it and open a terminal in the extracted folder; skip the clone command.

**What success looks like:** You should see a passage explaining HTTP 502 and a line starting with `Source: HTTP 502 bad gateway`. Next, ask “How do I configure lunar rover telemetry?” The demo should say it doesn't have enough evidence. You’ve just seen both a cited result and a deliberate refusal to guess.

If you're using C#, follow the [.NET launch and request commands](projects/dotnet/01-developer-knowledge-assistant/README.md) instead. Both apps start by quoting a passage, not generating an answer. Optional local model synthesis is explained in each project guide and is not needed for the offline mode.

## What’s ready to use

- **Study:** The 13 courses below have numbered lessons, examples, and practice. Each course's README explains where to start.
- **Run:** Both [project tracks](projects/README.md) have a working knowledge assistant, shared sample docs, and evaluation cases. The [RAG course](study-materials/rag/README.md) links each lesson to the matching practice.
- **Build next:** The broader course capstones are challenges to work through. Don't assume every capstone page has a finished application. Embedding-based search, a real identity system, and production deployment are extensions beyond the starter.

## Roadmap: learn in this order, or jump to what you need

| Phase | Courses | What you’ll practise |
| --- | --- | --- |
| 1. Get comfortable with the tools | [Linux](study-materials/linux/README.md) · [Python](study-materials/python/README.md) | Use a terminal, work with files, write a small program. |
| 2. Learn how models respond | [GenAI](study-materials/genai/README.md) · [Prompt engineering](study-materials/prompt-engineering/README.md) | Give a model a clear task and check the answer. |
| 3. Find evidence in documents | [Vector databases](study-materials/vector-databases/README.md) · [RAG](study-materials/rag/README.md) | Find relevant passages, cite them, and say when the evidence is missing. |
| 4. Connect tools and test behavior | [Agentic AI](study-materials/agentic-ai/README.md) · [MCP](study-materials/mcp/README.md) · [LLM evaluation](study-materials/llm-evaluation/README.md) | Let an app use selected tools and measure what works. MCP is a standard way to connect apps with tools and context. |
| 5. Package and operate an app | [Docker](study-materials/docker/README.md) · [Kubernetes](study-materials/kubernetes/README.md) · [Terraform](study-materials/terraform/README.md) · [Azure](study-materials/azure/README.md) | Package the app, deploy it when needed, and learn how to monitor and recover it. Cloud work is optional; check costs before provisioning anything. |

## How to get the most out of a lesson

Read what the concept is and why it matters. Run the example, change one thing, and predict the result before trying again. Move on when you can explain what changed and why. For lesson order, a suggested schedule, prerequisites by topic, and a personal progress checklist, see the [full study guide](COURSE-GUIDE.md).

- [Study materials and setup](study-materials/README.md)
- [Runnable Python and .NET projects](projects/README.md)
- [Learning resources](resources/README.md)
- [MIT license](LICENSE)
