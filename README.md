# Morninghill

Twelve skills for checking claims, coordinating projects and producing media with your AI assistant.

Open your project and send this message.

```text
Install all twelve Morninghill skills from
https://github.com/bloominburges/morninghill in this project.
Follow SETUP.md, find the right skills folder for this app,
keep my existing setup, and verify which skills are available.
```

Your assistant needs repository access and permission to edit this project. No new API keys are required.

## Try a skill

Start a new chat in the same project. In Codex, type `$` to pick a skill. In Claude Code, use `/` instead, such as `/doubt`. Try these prompts with your own material.

| Task | Example |
| --- | --- |
| [Check a claim](skills/doubt/SKILL.md) | `$doubt Check the claim in this renewal memo that faster support reduced churn. What else could explain the change, and which comparison would settle it?` |
| [Get a second opinion](skills/consult/SKILL.md) | `$consult Get an independent second opinion on this public grant proposal. Which scoring criterion has the weakest evidence?` |
| [Improve a draft](skills/aimhigh/SKILL.md) | `$aimhigh Redesign this weekly report so a director can spot decisions that need attention. Show how to test it against the current version.` |
| [Coordinate a project](skills/orchestrate/SKILL.md) | `$orchestrate Turn these release notes into a customer announcement and a support FAQ. Check dates and feature limits across both drafts.` |
| [Learn from a mistake](skills/learn/SKILL.md) | `$learn Our last forecast counted signed contracts as revenue. Draft a check that catches this mistake before the next review.` |
| [Evaluate an AI workflow](skills/aiengprinciples/SKILL.md) | `$aiengprinciples Design a trial comparing AI-assisted ticket routing with our current process. Measure missed urgent cases and staff time.` |
| [Map a process](skills/diagram/SKILL.md) | `$diagram Draw our refund process in D2. Show who approves exceptions, where requests stall and how customers hear back.` |
| [Capture authorized audio](skills/audiocapture/SKILL.md) | `$audiocapture Use FFmpeg to capture audio only from my authorized narration input. Check a ten-second sample for clipping before the full take.` |
| [Review a short video](skills/shorts-review/SKILL.md) | `$shorts-review Watch and listen to this product demo. Timestamp where the narration gets ahead of the picture and suggest trims.` |
| [Catch up on a project](skills/persistence/SKILL.md) | `$persistence Read the launch notes and decision log. What changed since Friday, and what still needs a decision? Leave everything unchanged.` |
| [Hand off operations](skills/relay/SKILL.md) | `$relay Prepare the weekly report handoff. Check the last successful run, next deadline, owner and pause conditions. Leave the schedule unchanged.` |
| [Compare independent reviews](skills/swarm/SKILL.md) | `$swarm Have independent reviewers assess this launch plan for support capacity, pricing and rollout risk. Reconcile their findings against the evidence.` |

## Check what’s available

Apps differ in how they discover skills. If a skill is missing from the menu, ask which skills the app recognized and which files it could only read directly. See [SETUP.md](SETUP.md) for app-specific guidance.

Use D2 to render diagrams and FFmpeg to record authorized audio. Video review requires access to sound and picture. Independent reviews require separate reviewers. Setup installs only the skills. [Gemini setup](skills/consult/GEMINI.md) is optional and may incur charges.

Optional guides · [Voice](SOUL.md) · [Project rules](AGENTS.md) · [Tools](TOOLS.md) · [Credentials](SECRETS.md)
