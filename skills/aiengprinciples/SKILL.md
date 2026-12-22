---
name: aiengprinciples
description: "Use $aiengprinciples to choose between simpler instructions, independent review and automation for an AI workflow."
---

# AI engineering principles

## How to use this skill

```text
$aiengprinciples I spend 20 minutes checking whether release notes omit breaking changes. I have ten minutes for review and no budget for new tools. Compare clearer instructions, a second reader and a repeatable check. Recommend a test. Advice only.
```

Identify the decision, the work the user still does and the cost of a consequential miss. Start with the simplest method that could meet the goal.

- Improve instructions when the evidence is already available and the task is unclear.
- Add a fresh reader when independent judgment could uncover costly omissions.
- Automate a stable, checkable step when someone can detect failures and handle exceptions. A check for missing change IDs may still miss a misleading description.

Recommend one setup against its strongest alternative. Explain why the evidence applies here, what is assumed and what remains uncertain. If no test data exists, give a provisional recommendation. Stay advisory unless execution is requested.

Compare on identical cases and equal total budgets. Include edge cases, human review time, false alarms, serious misses and upkeep. Check factual accuracy against originals. For taste, hide authorship and allow ties or rejection. For early detection, replay dated inputs in order, log the first justified call and use later outcomes only for scoring.

Set a stopping rule before testing. For example, reject a faster process that misses any known breaking change in the test set. Revisit the choice when the inputs, tools or failure costs change.
