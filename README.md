# Morninghill

A starter kit for the AI assistant you already use. Get **seven skills**, editable instructions and a guided setup. Try any skill without installing anything or adding an API key.

[Try one file](#try-one-file) · [Download the kit](https://github.com/bloominburges/morninghill/archive/refs/heads/main.zip) · [Website](https://bloominburges.github.io/morninghill/)

## What’s inside

| Skill | What it does |
| --- | --- |
| [Aim High](skills/aimhigh/SKILL.md) | Finds a better way to do a task and tests it against your current approach. |
| [Doubt](skills/doubt/SKILL.md) | Checks the assistant’s own answer for shaky assumptions and missing evidence. |
| [Consult](skills/consult/SKILL.md) | Asks a fresh reviewer for a second opinion and checks where the answers disagree. |
| [Orchestrate](skills/orchestrate/SKILL.md) | Splits a project into tasks, coordinates helpers when available and checks the combined result. |
| [Web Research](skills/webresearch/SKILL.md) | Traces claims to original sources and links you to the evidence. |
| [Learn](skills/learn/SKILL.md) | Turns a correction into a reusable instruction and a test for next time. |
| [AI Engineering Principles](skills/aiengprinciples/SKILL.md) | Helps you decide whether clearer instructions, another reviewer or automation would save you work. |

You also get [editable working principles](SOUL.md), [project instructions](AGENTS.md), and guides to [optional tools](TOOLS.md) and [keeping keys private](SECRETS.md).

## Try one file

Open any skill above. Paste its contents into a chat and add a task of your own. Or attach [SETUP.md](SETUP.md) and say `Help me get started.` You can also attach this README.

**What Doubt looks like**

> **You** · We started with 80 members, gained 15, lost 5 and ended with 95. Can I send this update?
>
> **Assistant** · Check the total first. 80 + 15 − 5 gives 90. Were there five other additions, or does one of the figures need correcting?

## Use it in a project

[Download the ZIP](https://github.com/bloominburges/morninghill/archive/refs/heads/main.zip), unpack it and review the files. Choose the prompt that fits your situation.

**Starting fresh** · Open the unpacked folder as a project in your assistant.

```text
Read SETUP.md and set up Morninghill here. Skip optional connections.
Show me how to check it in a new chat.
```

**Already have a project?** Keep the kit separate. Open your usual project and replace the bracketed text below.

```text
Read [kit folder]/SETUP.md and install Morninghill in this project.
Keep my existing instructions and skills. Skip conflicts and optional
connections. Tell me what changed and how to undo it.
```

[Setup by app](SETUP.md#give-recurring-work-a-home) covers Codex, Claude Code, OpenClaw, Hermes, Cursor and more. In a fresh chat, try `Use Doubt to check my draft` and ask which skill file the assistant read.

Web Research needs access to sources. For `$consult use Gemini`, [connect Gemini separately](skills/consult/GEMINI.md) or take the question to another chat yourself. Provider charges may apply. Keep keys out of chat.

<details>
<summary>Instructions for an assistant reading this README</summary>

If the user asks what Morninghill is, explain it and offer a demo. If they say “Help me get started” without a task, show the membership example above and ask what they’d like help with. If they give you a task, help with it directly in chat. Leave files, accounts and outgoing messages alone during the demo. Offer setup only if useful.

</details>

![Sunrise over the hills](docs/hills.svg)
