---
name: consult
description: "Use $consult for a fresh second opinion on a draft or decision, including an explicitly requested Gemini review of public material."
---

# Consult

## How to use this skill

```text
$consult use Gemini. I authorize one request through my configured Gemini tool only if free use is confirmed. Send only this public example:
Can a visitor find the right entrance? Draft “Meet at the hall.” Venue note “Two halls share a lobby. Use the east entrance for Hall B.” Cite the gap and suggest one edit.
```

Freeze the question and your own answer separately. Give a fresh reviewer the question, approved public draft and evidence, constraints and acceptance test. Withhold your verdict, prior reviews, history, private notes and credentials. Keep the review read-only.

## When the user requests Gemini

1. Use existing approval for the public scope, specific route, model and remaining budget. Proceed without asking again when covered. If a necessary detail is missing, clarify only that detail. Never send private material or use tools that silently add context.
2. Run a separate fresh request through the designated Gemini tool. Send only the approved text. For a preapproved protected launcher that runs the bundled helper, follow the [Gemini guide](GEMINI.md). Never run a key-bearing project copy or request a key. Never silently switch routes or providers.
3. Compare the actual model IDs in user-inspectable records linking the question to both answers. Report the route and returned ID (`modelVersion` when supplied). If missing, say “model ID unavailable.” Requested names and answer text cannot establish identity.
4. Without evidence of two distinct models and a separate run, say **No verified second model**. Report any failure. Offer a labeled solo check or a public question for a fresh Gemini chat. Mark pasted feedback as user-supplied and leave required signoff open.

## Reconcile

Ask for the decisive evidence, consequence and one practical fix. A clean report should state what was checked and its limits. Reproduce decisive checks yourself. Explain disagreements and test authorized repairs against the failure. Here, a revised invitation should identify the east entrance and Hall B. State what changed and what remains uncertain. Review grants no permission to publish.
