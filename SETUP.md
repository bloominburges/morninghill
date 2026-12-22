# Install Morninghill

Open the intended project in your app and send this message.

> Install all twelve Morninghill skills from https://github.com/bloominburges/morninghill in this project. Follow SETUP.md, find the right skills folder for this app, keep my existing setup, and verify which skills are available.

## Instructions for the assistant

Handle the download, placement and checks yourself. The request covers reversible project-local skill installation. Leave preferences, account access, trust, global settings and unrelated files alone. Honor any request for a preview. Otherwise proceed without asking again.

### 1. Find the active project and its skill folder

Check the selected app, profile, project ID when available and resolved root against the live session. A working directory alone doesn’t establish the destination. Resolve ambiguity before writing. If the app lacks local file access or project skill support, explain the exact blocker and report installation as unverified.

Use **one** project skill folder the running app scans. Reuse an existing supported location. Otherwise create the appropriate folder below if missing. Check the installed version’s discovery rules before choosing an alternative.

| App | Project location |
| --- | --- |
| [Codex](https://developers.openai.com/codex/skills) | `.agents/skills/` in the [primary project folder](https://learn.chatgpt.com/docs/projects) |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` at the project root |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `skills/` in the selected agent’s registered workspace |
| [Hermes](https://hermesagent.com/docs/user-guide/features/skills) | `.hermes/skills/` or existing `.agents/skills/` at a Git root already trusted for project skills. Check that discovery is enabled. |
| [Cursor](https://cursor.com/docs/context/skills) | Verify the active interface scans `.cursor/skills/` or `.agents/skills/` in the open project. |
| [OpenCode](https://opencode.ai/docs/skills/) | Verify `.opencode/skills/` in the active workspace. |

### 2. Install one revision

Resolve the [official repository](https://github.com/bloominburges/morninghill) to one commit. Fetch that revision into private temporary storage outside the project or reuse a verified local kit matching it. Use the same revision for this guide and all files. Inspect the contents without executing downloaded code. Reject unsafe paths and links escaping the destination.

Check each source directory under `skills/` for a matching `SKILL.md` name and description. Expect **aimhigh, doubt, consult, orchestrate, aiengprinciples, learn, diagram, audiocapture, shorts-review, persistence, relay, swarm**.

- Compare the app’s existing skill list, source paths and destination files. Reuse identical complete installs. Preserve conflicting names, modified files and unrelated content. Skip blocked items and continue with the rest.
- Copy each complete directory directly into the chosen folder, including supporting files such as `consult/GEMINI.md` and `consult/gemini.py`. Avoid extra nesting, duplicate copies and a second portable tree. Never run a provider test as part of installation.
- Use one writer. Privately record the revision, destination and planned changes, including absent paths. Keep immutable original backups outside shared or synced folders before edits. Create additions without replacement and merge only compatible missing items. Recheck original bytes before editing. Skip concurrent changes or changes without safe recovery.

**Upgrades.** Keep earlier installations, including skills absent from this release. Remove an older copy only on explicit request after verifying its location, ownership and contents against the recorded installation. Preserve uncertain or modified copies.

### 3. Verify availability

Compare every installed directory with the source manifest and file contents. Refresh the app’s skill index or start a fresh session in the same verified project. Check **all twelve names and their actual sources** in the app’s skill list, picker or registry. For example, check `$consult` in Codex or `openclaw skills list` in OpenClaw. In Hermes, check Morninghill’s `learn` through the skill index and `skill_view`. The built-in `/learn` command proves nothing about this skill.

Report the revision, project, folder, installed or reused names, and separately how many are verified available. Identify each missing, shadowed or unverified skill and the exact next check. Files alone cannot prove discovery. If you cannot refresh or inspect the list, say so.

> Example — Files match for 12/12. Verified available 11/12. The picker still shows a different consult. I preserved it. Check the source selected for consult in a fresh project chat.

### Resume or undo

On resume, recheck authority and destination against the original record. Reuse verified matches, finish missing work and preserve unexpected differences. On “Undo setup,” reverse only owned, unchanged edits in reverse order using the original backups. Verify the result. Skip declined steps, pause until asked to resume and stop immediately on request. Leave completed work intact unless asked to undo it.

## Only on request

**Preferences.** Save just the requested guidance in the app’s active project instructions. Preserve rule precedence and existing wording. Merge compatible additions once. Adapt any [AGENTS.md](AGENTS.md) links to the actual installed paths relative to the instruction file. Omit missing links. Check a distinctive saved rule in a fresh chat without repeating it.

**Specialist.** Ask only what’s missing, one question at a time. Establish the name, recurring job, good example, priorities, permissions and what may pass between assistants in either direction. Default to private. Draft a brief and harmless test. Only on a separate setup request, confirm and select a new project or folder, a separate registered OpenClaw agent and workspace, or a separate Hermes profile and folder. Merge the brief there. Leave the original untouched. Copy no access, secrets or history. Verify the destination and distinctive behavior in a fresh chat.

**Connections.** See [Tools](TOOLS.md), [Secrets](SECRETS.md) and [Gemini](skills/consult/GEMINI.md) in the source kit. Use existing authorized tools within agreed limits. Before adding access, explain data sharing, cost, permissions and removal. Confirm sends, purchases and publication. Keep passwords, keys, recovery and consent with the owner outside chat.
