# 10 — Statistics, Confidence and Experiment Design

## Start here: Measure improvement on the same questions

A paired comparison runs the old and new versions on the same cases. It shows which specific cases improved or regressed. A small dataset can be useful for catching known problems, but it does not justify a broad claim about all real users.

### Worked example

On five synthetic cases, old outcomes are pass, pass, fail, pass, fail. New outcomes are pass, fail, pass, pass, pass. The totals go from 3/5 to 4/5, but case 2 regressed while cases 3 and 5 improved. If case 2 is permission filtering, the regression matters more than the average.

### Try it yourself

Count wins, losses and unchanged cases. Then decide whether “quality improved by 20 percentage points in production” follows from these data.

**Expected result:** Two wins, one loss, two unchanged. The observed score on this exact fixture rose from 60% to 80%; that is not a production estimate. Grow a representative held-out set and assess uncertainty before making a wider claim.

## Reference notes

Read the details below after you can explain the example in your own words.

## Why a score needs context

Suppose a new prompt improves evaluation accuracy from 82% to 86% on 25 examples. That may look useful, but a small dataset can produce unstable estimates. The apparent improvement may not hold for new users or different input types.

Evaluation needs careful experiment design and interpretation.

## 1. Sample size and uncertainty

A measured score is an estimate based on sampled examples. More representative cases generally reduce sampling uncertainty, but dataset quality matters just as much as size.

Report:
- Number of examples.
- Dataset version and sampling method.
- Score and per-category breakdown.
- Confidence interval or uncertainty estimate where appropriate.
- Model and prompt versions.
- Known limitations.

## 2. Paired comparisons

When comparing prompt A and prompt B, run both on the same test cases. This makes it easier to see which cases improved or regressed. Do not compare one random set for A with a different set for B and assume the difference is caused by the prompt.

## 3. Confidence intervals

A confidence interval communicates uncertainty around a measured statistic. The method depends on the metric and sampling assumptions. For binary success rates, binomial intervals may be suitable. For paired differences, use a method that preserves pairing.

Do not claim statistical significance from a raw percentage change alone.

## 4. Segment the results

Overall averages can hide a regression for a particular language, task, tenant, or risk category. Break results down by meaningful cohorts, but avoid over-interpreting tiny groups.

## 5. Controlled experiments

Change one major factor at a time where possible:
- Model version.
- Prompt version.
- Retrieval top-k.
- Chunking.
- Generation settings.
- Tool schema or routing.

Record the hypothesis, experiment plan, acceptance criteria, and rollback threshold before running the experiment.

## Practice exercise

Compare two prompt versions on the same 50 synthetic cases. Report total scores, per-category results, paired wins/losses/ties, and uncertainty limitations. State what additional evidence would be needed before a production rollout.

## Self-check

- Why is an 86% score on 25 examples uncertain?
- Why use paired test cases when comparing prompts?
- What does a confidence interval describe?
- How can aggregate metrics hide a subgroup regression?
- Why write the hypothesis before an experiment?

## Official references

- NIST statistical guidance: https://www.itl.nist.gov/div898/handbook/
- scikit-learn model evaluation: https://scikit-learn.org/stable/modules/model_evaluation.html
