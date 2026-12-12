# 01 — RAG Fundamentals and When to Use RAG

**Start with this question:** “What does HTTP 502 mean, and what should I check first?” You can follow this lesson without knowing embeddings, vector databases, or any AI framework.

## 1. What is RAG?

**Retrieval-augmented generation (RAG)** means looking up relevant information before asking a language model to write an answer. Think of it like answering a support question with the runbook open. **Retrieval** finds a useful passage. **Generation** uses that passage to explain the answer.

If you've already pasted the right passage into the prompt, you may not need a retrieval step. RAG helps when the application has to find that passage for you.

## 2. Why does it matter, and when should you use it?

A model may know what a 502 means in general. It cannot know which logs your team checks first unless it has access to that information. A retrieval step can find the team's current runbook and give the model something concrete to cite. It is useful for changing information such as support articles, approved internal docs, manuals, and team procedures.

| Situation | Start with | Why |
| --- | --- | --- |
| You already have the relevant paragraph and only need a summary. | A normal prompt | The model already has the context it needs. |
| The answer depends on whichever approved runbook is current. | RAG | Find the right evidence at the time of the question. |
| You want a model to follow a particular style consistently. | Examples in the prompt; consider fine-tuning if needed | That's a behavior problem, not a document search problem. |
| You need to calculate a total or enforce a fixed rule. | Normal application code | A calculator or rule does not need retrieval or a language model. |

## 3. Worked example: follow one question through the system

1. **Prepare the sources.** The lab reads titles and paragraphs from a few Markdown files. A larger system often does this ahead of time and stores passages in a searchable index. This is called *indexing*.
2. **Ask the question.** Use “What does HTTP 502 mean?” as the search query. At this point the system is doing work for one request, so this part is called *query time*.
3. **Find evidence.** The demo looks for important words shared by the question and a passage. The words `HTTP` and `502` match the [sample 502 runbook](../../projects/python/01-developer-knowledge-assistant/knowledge/http-502.md). The Python setup and Linux status docs do not provide that evidence.
4. **Return an answer with a source.** The lab prints the passage exactly and shows the file it came from. In a full RAG application, a language model would receive the question and the selected passage, then write an answer your app could check and cite. The lab deliberately skips the model so you can see what retrieval contributes on its own.

Example of a grounded answer a model could write from this passage: “A 502 means the gateway got an invalid response from an upstream server. Start by comparing the gateway and upstream logs for the same request.” The source matters: it lets you check that the suggested first step didn't come from nowhere.

## 4. Try it: what changes when the source goes away?

You need Python 3.11 or newer and a copy of this repository. No API key or packages to install. From the repository root, run:

```bash
cd projects/python/01-developer-knowledge-assistant
python assistant.py "What does HTTP 502 mean?"
```

If your terminal doesn't recognize `python`, use `python3` or `py -3`. Expected output:

```text
HTTP 502 means a gateway received an invalid response from an upstream server. Check the gateway and upstream application logs for the same request before choosing a fix.
Source: HTTP 502 bad gateway (knowledge/http-502.md)
```

Now predict what happens if the assistant has the same question but not that runbook. This command filters the source out for one run. **It does not delete or edit any file.** Run it from the same folder:

```bash
python -c "from assistant import answer, load_sources; sources = [s for s in load_sources() if s.id != 'http-502']; print(answer('What does HTTP 502 mean?', 'learner', sources)['answer'])"
```

Expected output:

```text
I don't have enough matching evidence in the sample docs.
```

The question didn't change; the evidence did. That's why a reliable assistant must know when to stop and say it doesn't have enough information. See the [full offline lab](../../projects/python/01-developer-knowledge-assistant/README.md) for a walkthrough of access filtering and the evaluation cases.

## Connect this lesson to code

Run a cited request, then remove the evidence for one run.

- [Python project](../../projects/python/01-developer-knowledge-assistant/README.md)
- [.NET project: Start without any model](../../projects/dotnet/01-developer-knowledge-assistant/README.md#start-without-any-model)

## 5. How do you tell whether it worked?

Ask two separate questions: **Did retrieval find the right passage?** And **is every important claim in the answer supported by that passage?** You can get a plausible answer even if search found the wrong document. You can also find the right document and still produce an unsupported answer. Test both as the system grows.

Try replacing `HTTP 502` with a vague phrase such as `gateway problem`. If the simple search no longer finds a match, that illustrates a tradeoff, not proof the docs are absent: keyword search struggles when the question and document use different words. The next lesson explains where better search fits.

## Self-check

1. **If the right paragraph is already supplied, do you need RAG?** Not necessarily. Start with a normal prompt.
2. **What should the assistant do when no allowed source offers enough evidence?** Say it can't answer from those sources or ask a more specific question, rather than guessing.
3. **Does a citation prove an answer is correct?** No. Open the cited source and check whether it actually supports the claim.

**Next:** [RAG architecture and end-to-end data flow](02-rag-architecture-and-end-to-end-data-flow.md).

## Further reading

- [OpenAI embeddings guide](https://platform.openai.com/docs/guides/embeddings)
- [OpenAI file search guide](https://platform.openai.com/docs/guides/tools-file-search)
