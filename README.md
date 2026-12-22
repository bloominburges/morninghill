![Morninghill](docs/hills.svg)

# Morninghill

Seven small guides for the AI assistant you already use. Catch a shaky claim, get a second opinion or turn a correction into a habit.

[Visit Morninghill](https://bloominburges.github.io/morninghill/) · [Download the ZIP](https://github.com/bloominburges/morninghill/archive/refs/heads/main.zip) · [Read the setup guide](SETUP.md)

## Try it in one message

Attach this README or [SETUP.md](SETUP.md) to a chat and type **“Help me get started.”** Add a task if you have one. You can try this without installing anything or getting an API key.

> Help me get started. Write a family text. Supper moved from five to six, same hall. We need chairs. I’d rather get texts than calls.

Here’s a draft you could send.

> Supper’s at 6 instead of 5, same hall. If you can bring chairs, please text back with how many. No need to call!

**For the assistant reading this file** · If the person includes a task, help with it straight away in chat. Leave files, accounts and outgoing messages alone during the demo. If they ask what Morninghill is, explain it and offer a demo. If they say “Help me get started” without a task, give this example in your first reply, even if this is the only file you have.

> I can help right here. Here’s how I’d check a club update before you send it.
>
> You started with 80 members, welcomed 15 and lost 5. That makes 90, five short of the reported 95. Were there five more additions, or does a figure need correcting?
>
> What would you like help with? Try pasting a draft.

## Keep it in a project

Download the ZIP, unzip it and review the files before opening the folder. Use an assistant that can edit project files.

**Fresh start** · Open the extracted folder containing `SETUP.md` as your project.

> Read SETUP.md and set up Morninghill in this project. Skip optional connections. Show me how to check it in a new chat.

**Existing project** · Keep the extracted kit separate. Open your usual project and replace the bracketed text with the kit’s location.

> Read [kit folder]/SETUP.md. Install Morninghill in my current project. Preserve my instructions and preferences. Skip conflicts and optional connections. Tell me what changed and how to undo it.

In a new chat in that project, try a prompt below. Ask which skill file the assistant used. If it can’t find the skill, attach the linked file directly.

## Seven skills to try

| Skill | Copy into chat |
| --- | --- |
| [doubt](skills/doubt/SKILL.md) | `$doubt Sales rose after our redesign. Can we say it caused the increase?` |
| [aimhigh](skills/aimhigh/SKILL.md) | `$aimhigh We assign volunteers by group text. Find a better way and a fair test.` |
| [consult](skills/consult/SKILL.md) | `$consult Use Gemini for an independent check. A $100 price rises 20% then drops 20%. What’s the final price?` |
| [orchestrate](skills/orchestrate/SKILL.md) | `$orchestrate Plan a one-hour workshop with two talks and questions. Check the invitation against the agenda.` |
| [learn](skills/learn/SKILL.md) | `$learn We counted replies as people. Draft a check for next time without saving it.` |
| [webresearch](skills/webresearch/SKILL.md) | `$webresearch Can I take a folding bike on the London Underground? Link the official rule.` |
| [aiengprinciples](skills/aiengprinciples/SKILL.md) | `$aiengprinciples How could we test whether a second AI reviewer improves our release notes?` |

The `$` names are shorthand. If your app doesn’t recognize them, ask it to read the skill by name. Web research needs access to sources. For a second opinion, use an authorized connection or paste the question into a separate chat yourself. [Gemini setup is optional](skills/consult/GEMINI.md). Provider charges may apply. Keep keys out of chat.
