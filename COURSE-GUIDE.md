# Developer AI Journey: study guide

Use this after you pick a route from the [repository homepage](README.md). For an operating-system and tooling checklist, open [Study Materials: Preparation and Prerequisites](study-materials/README.md).

## Prerequisites

You do not need to know every tool before starting. The prerequisites depend on the course.

### Minimum prerequisites to begin

- A computer that can run a modern code editor and terminal.
- Ability to install approved developer tools.
- Basic file and folder navigation.
- Willingness to read command output and troubleshoot errors.
- Git and GitHub account for saving and tracking exercises (recommended).
- Internet access for official documentation and downloading packages.

### Helpful foundations by topic

| Topic | Useful prerequisite |
|---|---|
| Linux | None beyond basic computer use; terminal skills are taught from the beginning. |
| Python | No advanced programming required. Start with variables, conditions, loops, and functions in the course itself. |
| GenAI | Basic programming and ability to send an HTTP request are helpful. |
| Prompt engineering | Basic understanding of what an LLM does is useful, but the course introduces the concepts. |
| Vector databases | Basic Python lists, dictionaries, functions, JSON, and an understanding of embeddings. The first lessons explain the vector concepts. |
| RAG | Basic programming and files are enough for the first lab. Learn APIs and embeddings when moving beyond the lexical search baseline. |
| Agentic AI | Python functions, classes, exceptions, modules, JSON, REST APIs, and basic async/await. |
| MCP | Basic programming, JSON, HTTP, and familiarity with client/server concepts are useful. See the MCP README for its exact prerequisites. |
| LLM evaluation | Basic GenAI and application testing concepts are helpful. |
| Docker | Terminal usage and basic application/HTTP knowledge. Linux familiarity is helpful. |
| Kubernetes | Docker/container fundamentals, YAML, networking, and basic Linux concepts. |
| Terraform | Command-line basics, cloud fundamentals, and basic networking and identity concepts. |
| Azure | Basic programming, HTTP, Git, and command-line familiarity. Prior Azure experience is not required. |

Each course README is the source of truth for its detailed prerequisites and lab setup. When a course depends on another track, follow the link in that course's README.

---

## How to study each lesson

Use the same learning routine across the repository. The material is intended to be practised, not just read.

### Step 1 — Understand the problem first

Before running a command or copying code, identify:

- What problem does this tool or concept solve?
- Why would a developer need it?
- What happens if I do not use it?
- In what situation should I choose another approach?

### Step 2 — Learn the terminology in plain language

Understand each new term before memorising it. For example, when learning Docker, understand the difference between an image and a container. When learning RAG, understand the difference between a document, a chunk, an embedding, and a retrieved result.

### Step 3 — Read the example line by line

Do not copy a long command or code block without understanding it. Identify its inputs, outputs, side effects, permissions, and assumptions.

### Step 4 — Run a small, safe example

Start with local or synthetic data. Run one command at a time. Inspect the output. Use disposable resources with clear names for labs.

### Step 5 — Change something and predict the result

Change one input, setting, or parameter. Predict what should happen before running the example. This is how I learn the relationship between the code and its behaviour.

### Step 6 — Test failure cases

Try an invalid input, missing configuration, unavailable service, or unexpected response. Learn how the error appears and how to troubleshoot it.

### Step 7 — Complete the exercise and self-check

Every detailed lesson should include practice activities and self-check questions. Try to answer the questions without looking at the explanation. Revisit the lesson when I cannot explain the result.

### Step 8 — Build and document

Complete the mini-project or capstone. Record setup steps, versions, assumptions, commands, test results, screenshots where useful, and known limitations.

---

## Recommended environment and tools

I do not need to install every tool on day one. Install a tool when a lesson requires it.

| Tool | Why it is useful |
|---|---|
| Visual Studio Code or Visual Studio | Edit and debug source code. |
| Git and GitHub | Version control, branches, commits, and collaboration. |
| Python and virtual environments | Run Python lessons and AI SDK examples in isolated environments. |
| .NET SDK | Build ASP.NET Core APIs and .NET integrations. |
| PowerShell, Bash, or a Linux terminal | Practise commands and developer workflows. |
| Docker Desktop or Docker Engine | Run containers and local supporting services. |
| kubectl and a local Kubernetes option | Practise Kubernetes when that phase begins. |
| Terraform CLI | Validate and plan infrastructure changes. |
| Azure CLI | Inspect and manage authorised Azure resources. |
| Postman or an equivalent HTTP client | Test API requests and responses. |

Use supported versions from the official documentation and record the versions used in each project. Tool availability and installation steps can vary by operating system.

---

## Recommended study schedule

The following is a flexible first-pass estimate, assuming around 1–2 focused hours per day. It is not a deadline and does not include all project, revision, or cloud troubleshooting time.

| Phase | Topics | Suggested time |
|---|---|---:|
| 1 | Linux, Python, and Git habits | 3–4 weeks |
| 2 | GenAI fundamentals and prompt engineering | 1–2 weeks |
| 3 | Vector databases and RAG | 2–3 weeks |
| 4 | Agentic AI, MCP, and LLM evaluation | 3–4 weeks |
| 5 | Docker, Kubernetes, Terraform, and Azure | 4–6 weeks |

A learner with software development experience can shorten the foundation phase and spend more time on AI retrieval, evaluation, security, and deployment. Do not rush past a topic that is needed by the next project.

---

---

## Quality, security, and responsible engineering principles

These rules apply across every course and project:

- **Validate input:** never assume user input, external API responses, or model-generated output is correct.
- **Enforce access in trusted code:** prompts are not an authorisation boundary. Check identity and permissions on the backend.
- **Use least privilege:** tools and service identities should have only the permissions they need.
- **Treat retrieved content as untrusted:** documents and tool outputs can contain misleading or malicious instructions.
- **Protect secrets:** do not commit API keys, passwords, tokens, certificates, company configuration, customer data, or production logs.
- **Control side effects:** require approval for consequential or irreversible actions.
- **Bound resource use:** set limits for retries, timeouts, concurrency, output size, model tokens, and spend.
- **Test failure paths:** include invalid input, unavailable services, timeouts, partial failures, and permission denial.
- **Measure quality:** evaluate whether retrieval and generated answers are useful, grounded, and safe.
- **Observe the application:** use structured logs, metrics, traces, alerts, and correlation IDs.
- **Plan recovery:** understand backups, restore procedures, data retention, and incident response.
- **Clean up labs:** cloud resources, containers, volumes, and databases can persist or incur cost. Verify before deleting anything.

Use synthetic, public, or explicitly approved data in learning exercises.

---

## Course progress checklist

Use this checklist as a personal progress tracker. The course README inside each folder contains the lesson-by-lesson roadmap.

- [ ] I can navigate a terminal and explain basic Linux files, permissions, processes, and networking.
- [ ] I can write Python functions, work with collections, handle exceptions, use modules, and call APIs.
- [ ] I can use Git branches and commits and keep secrets out of repositories.
- [ ] I can explain the basic role and limitations of an LLM.
- [ ] I can write structured prompts and validate model outputs.
- [ ] I understand embeddings, vector search, metadata filters, and retrieval quality.
- [ ] I can explain and build a basic RAG pipeline with source references.
- [ ] I understand an agent loop, tool calling, validation, state, and human approval.
- [ ] I can expose a permitted tool or resource through MCP.
- [ ] I can create evaluation cases and measure application quality.
- [ ] I can build and troubleshoot Docker images and containers.
- [ ] I understand Kubernetes workloads, services, configuration, and basic troubleshooting.
- [ ] I can create and review Terraform plans and understand state.
- [ ] I can deploy and operate an application on Azure with identity, monitoring, security, and cost controls.
- [ ] I have built and documented an integrated Developer Knowledge Assistant.

---

---

## Official documentation and learning references

Use the official documentation when installing tools, selecting versions, configuring cloud services, or implementing provider-specific code.

- [Python documentation](https://docs.python.org/3/)
- [Microsoft .NET documentation](https://learn.microsoft.com/dotnet/)
- [Microsoft Learn — Azure](https://learn.microsoft.com/azure/)
- [Docker documentation](https://docs.docker.com/)
- [Kubernetes documentation](https://kubernetes.io/docs/)
- [Terraform documentation](https://developer.hashicorp.com/terraform/docs)
- [OpenAI platform documentation](https://platform.openai.com/docs/)
- [Model Context Protocol documentation](https://modelcontextprotocol.io/docs/)
- [Qdrant documentation](https://qdrant.tech/documentation/)
- [pgvector](https://github.com/pgvector/pgvector)

Provider APIs, product names, model availability, SDK versions, pricing, quotas, and cloud capabilities change. Verify current official documentation before using an example in a real project.
