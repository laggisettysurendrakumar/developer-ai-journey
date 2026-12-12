# 09 — Model Selection, Quality and Benchmarks

## Start here: Pick a model using your own acceptance rules

Model selection is choosing a model that fits your actual users, required quality, latency, and cost. A leaderboard can help you shortlist, but it cannot tell you whether your app cites the right runbook or can answer within its budget.

### Worked example

Use a pretend five-case evaluation. Model A gets 4 of 5 correct, cites every source it uses, and takes 450 ms in the sample. Model B gets 5 of 5 correct under a task-only rubric but invents a citation in one answer and takes 700 ms. Your requirements are at least 4 of 5 task checks, zero invented citations, and latency at or below 600 ms in this toy test.

### Try it yourself

Pick the eligible model and state what more you'd measure before a real release. Which requirements are hard gates versus a number you use to compare contenders?

**Expected result:** A is the only eligible candidate. B misses the citation and latency gates even with a higher task score. In a real comparison, use the same dataset, prompts, configuration and measurement conditions, and collect enough requests to meaningfully assess latency percentiles.

## Reference notes

Read the details below after you can explain the example in your own words.

## There is no best model for every workload

Different models have different strengths, latencies, costs, context limits, modalities, and availability. Select a model using actual application requirements and representative tests.

## 1. Define the task before comparing models

Write down:
- What input the model receives.
- What output the application requires.
- What counts as a correct result.
- How much latency users can tolerate.
- The volume of requests.
- Data sensitivity and residency constraints.
- Cost limits.
- Required tools, modalities, context length, and structured output support.

## 2. Build an evaluation dataset

Create representative examples containing:
- Common cases.
- Difficult cases.
- Ambiguous questions.
- Missing information.
- Out-of-scope requests.
- Adversarial or prompt-injection attempts.

Label the expected behaviour. For generative tasks, evaluation may require rubrics or human review rather than exact text matching.

## 3. Useful quality dimensions

- Task correctness.
- Factuality and grounding.
- Completeness.
- Instruction adherence.
- Structured-output validity.
- Robustness to ambiguous input.
- Safety and policy compliance.
- Latency and cost.

A model may score well on a public benchmark but perform poorly on your application's domain data.

## 4. Compare consistently

Use the same dataset, prompt version, parameters, and evaluation rubric for each candidate. Repeat tests where output variability matters. Record model version and evaluation date because provider models can change.

## 5. Understand trade-offs

A smaller/cheaper model may be suitable for simple classification. A more capable model may be justified for complex reasoning or multimodal tasks. A pipeline can use different models for different steps, provided the design is tested and not made unnecessarily complex.

## Practice exercise

Choose three model candidates that are available to your project. Define an evaluation set of 20 synthetic tasks, score output quality, measure latency and usage cost, and document the final selection and trade-offs.

## Self-check

- Why should model selection begin with requirements?
- Why can public benchmark scores be insufficient?
- Which quality dimensions matter beyond fluent text?
- Why record the model version and prompt version?
- How can a multi-model design increase complexity?

## Official references

- OpenAI model documentation: https://platform.openai.com/docs/models
- HELM evaluation project: https://crfm.stanford.edu/helm/
- MLCommons benchmarks: https://mlcommons.org/
