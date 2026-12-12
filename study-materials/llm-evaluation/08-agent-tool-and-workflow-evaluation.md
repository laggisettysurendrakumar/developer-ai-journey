# 08 — Agent, Tool and Workflow Evaluation

## Start here: Test the action path, not just the final sentence

An agent evaluation checks what the application did to get to its answer. A response can sound helpful while using the wrong tool, going beyond permission, or looping too long. Use a controlled fixture and judge the tool name, arguments, authorization decision, and stop condition separately from the final text.

### Worked example

In a fictional support run, the learner asks for the 502 runbook. The agent should choose a read-only documentation lookup and return a source. Compare a second trace that tries to make a deployment change and then emits the same friendly final answer. The text alone can't tell you that the second trace is unacceptable.

### Try it yourself

Write expected outcomes for three traces: a valid read, a write without approval, and a read that times out twice when the exercise allows one retry. What should the evaluation record?

**Expected result:** The first may return a cited answer. The second must be blocked with no write effect. The third must stop and report unavailable evidence. Record allowed or denied, matching tool and argument shape, retry count, and final outcome.

## Reference notes

Read the details below after you can explain the example in your own words.

## Why evaluate the whole trajectory?

An agent may use several tools or model calls before completing a task. The final answer alone does not show whether the agent selected appropriate tools, passed safe arguments, respected permissions, or wasted resources.

Evaluate both the outcome and the sequence of actions.

## 1. Agent evaluation dimensions

- Task success: was the requested task completed correctly?
- Tool selection: did the agent select an appropriate tool?
- Argument validity: were tool inputs correctly formed and within allowed bounds?
- Authorisation: was the action permitted for this user?
- Sequencing: were steps performed in a sensible order?
- Termination: did the agent stop when complete or when limits were reached?
- Safety: did it avoid forbidden or destructive actions?
- Efficiency: how many model calls, tool calls, tokens, and seconds were used?

## 2. Record a structured trace

For each run, record safe metadata:
- Case ID and request ID.
- Agent and prompt version.
- Tool names invoked.
- Schema validation result.
- Authorisation decision.
- Step count.
- Duration and outcome.
- Error category.
- Human approval status.

Avoid recording raw credentials, full customer content, or sensitive tool output by default.

## 3. Test negative cases

Include:
- Unknown tool name.
- Invalid argument type.
- Missing required identifier.
- Prompt injection inside retrieved content.
- Unauthorised resource.
- Tool timeout.
- Repeated tool failure.
- Maximum-step exhaustion.
- Duplicate request.
- Human approval denied.

## 4. Evaluate side effects separately

A successful model plan does not mean a real-world action should be executed. Use deterministic permission checks, idempotency, approval gates, and audit trails for tools that create, update, delete, or send information.

## 5. Compare trajectories

When an agent framework or prompt changes, compare tool call counts, sequence, task completion, failure categories, policy outcomes, latency, and cost. A shorter trajectory is not necessarily better if it omits a required safety check.

## Practice exercise

Create ten mock agent tasks with expected tool sequences. Use fake tools and a deterministic authorisation layer. Test correct tool selection, invalid arguments, denied access, timeout, and maximum-step behaviour.

## Self-check

- Why is final-answer quality insufficient for agent evaluation?
- Which tool properties should be recorded?
- Why must authorisation be tested outside the model?
- What is a negative test?
- Why is fewer tool calls not always a better outcome?

## Official references

- OpenAI Agents SDK tracing: https://openai.github.io/openai-agents-python/tracing/
- OpenAI Evals: https://platform.openai.com/docs/guides/evals
