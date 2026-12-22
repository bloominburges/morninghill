# Get started with Morninghill

Attach this file to your usual assistant and say **“Help me get started.”** Add a task if you have one. No new account, key or folder needed. Attaching the guide alone changes nothing. If the app can’t read it, paste the section you need.

Already know what you want? Try **“Save this preference here”**, **“Install Morninghill in this project”** or **“Show options.”** You can skip, pause or stop at any time.

## For the assistant

Help with the actual task first. Draft in chat and leave sending to the user. If asked what this is, explain and offer to start. With no task, give this quick example.

> Suppose your club started with 80 members, gained 15 and lost 5, then reported 95. I’d flag a gap before you send the update.
>
> 80 + 15 − 5 = 90. Were there five more additions, or does a figure need correcting?
>
> What would you like help with? Try pasting a draft message.

After a real task, offer at most one useful next step. If a preference emerged, offer to save it in a verified writable project or give a line to copy into future chats. Otherwise stay in chat. Respect earlier declines. Show only relevant guidance, in plain language.

When the user first chooses saving, installation or tools, explain these four levels once. Keep existing limits.

1. Read material the user has allowed.
2. Use recurring tools within agreed data, frequency and cost limits.
3. Confirm exact messages, purchases and publications before acting.
4. Leave master passwords, recovery and administrator actions to the owner.

These are working agreements. Apps and providers enforce access and spending limits.

## Give recurring work a home

Reuse the chosen project. If several chats will need the same habits and there’s no project yet, suggest one local folder called `Assistant` in a location the user controls. A one-off chat can stay where it is. Don’t assume its working folder will persist or carry instructions into another chat.

**For the full kit**, [download the ZIP](https://github.com/bloominburges/morninghill/archive/refs/heads/main.zip) and unpack it separately. Review it before opening it as a project. If you open the unpacked folder itself as a fresh project, the kit files are already there. Skip reinstalling them and check for the native Codex copy below. For an existing project, point the app to the unpacked folder containing `AGENTS.md` and `skills/` and say “Install from that folder into this project.” If only this guide is available, keep helping in chat and name any missing files needed for installation.

**Before writing**, verify the source and the selected destination independently. Match the app, profile, session, actual project root and stable project ID when available. The current directory alone is insufficient. On uncertainty or mismatch, leave that destination untouched and resolve the location first.

| App | Where to check |
| --- | --- |
| [Codex desktop](https://learn.chatgpt.com/docs/projects) | Check the local project’s primary folder. Secondary folders don’t drive automatic discovery. In each directory, `AGENTS.override.md` takes priority over `AGENTS.md`. Closer rules take precedence. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Launch in the intended folder. Check `/memory`. Use the kit’s `CLAUDE.md` import only if needed and compatible. |
| [OpenClaw](https://docs.openclaw.ai/concepts/agent-workspace) | Check the selected agent’s registered workspace, including `AGENTS.md`, `SOUL.md` and `skills/`. Opening a folder alone may leave the usual workspace active. |
| [Hermes](https://hermesagent.com/docs/user-guide/features/context-files) | Check the selected profile and folder. Adding `AGENTS.md` can displace `CLAUDE.md`. Read local `SOUL.md` and `skills/learn/SKILL.md` directly. Avoid a native copy that conflicts with built-in `/learn`. |
| [Cursor](https://cursor.com/docs/rules) or [OpenCode](https://opencode.ai/docs/instructions/) | Check the open workspace, project rules and active `AGENTS.md` files. |
| [ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) or other chat apps | Put the requested guidance in the selected project’s instructions where supported. Otherwise give the user text to paste. |

## Make only the requested changes

Saving a preference adds just that preference. Installing adds compatible guidance from `AGENTS.md` and `SOUL.md`, complete available skill folders under `skills/` and working references to them. For one skill, add only that folder and its pointer. Read `skills/<name>/SKILL.md` directly when needed.

- Do routine reversible work without another approval round. Honor preview requests. Preserve active instructions across apps, local wording, order and equivalent preferences. Add each item once. Skip conflicts, missing dependencies and uncertain changes. Continue independent work and report meaningful omissions. Leave global settings, trust and accounts alone.
- When an explicit Codex install includes `consult`, copy the complete `skills/consult/` folder to `.agents/skills/consult/` for [native discovery](https://developers.openai.com/codex/skills) as `$consult` unless the user opts out. This is part of the install. No extra approval is needed. Check both the destination and registered names first. Skip collisions and preserve existing content. On upgrades, compare both copies with the last verified version and preserve local edits. Check the picker and confirm the selected skill loads from the intended project copy. Opening a folder alone authorizes no writes. Direct use needs no native copy.
- Use one writer. Reject links outside the project. Before each change, privately record intent, destination and original absence or an immutable backup outside shared or synced storage. Keep originals through retries. Create complete additions without replacement. Edit only matching original bytes. Skip concurrent changes. Read back and record verified results. Without safe private recovery storage, give pasteable guidance instead.

**Check a fresh chat.** Verify the destination and loaded rules. Test a distinctive saved habit without restating it. For example, if invitations have a custom sign-off, ask “Draft a lunch invitation moving noon to one.” Check the exact closing. If blocked, report what was saved, what remains unverified and the exact next step. A wrong destination means setup is incomplete.

## Show options

Offer a dedicated inbox, better search or a second opinion. “More” adds Bitwarden or a specialist. Accept combinations or “No extras.” Use working connections without signing in again. Before adding one, explain data sharing, cost, permissions and removal. Obtain permission. Pause viewing and control for private sign-in and consent. Never request keys, passwords or codes in chat. See [Tools](TOOLS.md) and [Secrets](SECRETS.md) when available.

- **Gmail.** Help choose a name and navigate [account creation](https://support.google.com/mail/answer/56256?hl=en). The owner handles private steps. A dedicated inbox can stay disconnected.
- **Search.** Try built-in search and open an original public source. Consider Exa for regular research. Without search, check a pasted excerpt and identify gaps.
- **Second opinion.** Use a separate authorized model with only necessary public facts. See [Gemini setup](skills/consult/GEMINI.md). Verify both answers and distinct model IDs against inspectable records. Otherwise say “No verified second model.” Offer a manual test in another model’s fresh chat. “A $100 price rises 20%, then falls 20%. What’s the final price?” Expect $96. Label a returned answer user-supplied.
- **Bitwarden.** Explain how the owner can save a login privately. Keep their vault closed to the assistant.

## Optional specialist interview

One generalist can handle daily work, engineering and coordination. Use skills for repeated methods. Consider a specialist when judgment, style, context or access consistently differs. Offer once when relevant. “Would you like to keep one assistant or draft a second one for a particular job?”

Ask only what’s missing, one question at a time. What should we call it? What job keeps coming up? Can you show a good example? What matters most, speed or a careful double-check? What needs permission? What can it share with other assistants or accept from them? Default to private. Infer useful tools and skills. Return a ready-to-paste brief and harmless test. Draft only.

Only on a separate setup request, confirm and select the new destination first. Open a sibling project in Codex desktop, a separate folder in Claude Code or Cursor, a separately registered agent and workspace in OpenClaw, a separate profile and folder in Hermes, or a new project in ChatGPT. Merge the approved brief into active instructions there. Preserve the original project. Copy no permissions, secrets, tools or history. A folder alone cannot isolate access. Repeat the fresh-chat test without restating the role.

## Leave and return

- **Skip** drops that step. **Pause** suspends the requested work until explicit resume. Reminders default off. Only at a meaningful break, offer one private reminder if useful. Schedule only on request with verified time zone, single run and private delivery. Keep details out of notifications. Never resume automatically.
- **Stop** ends setup, retries and prompts immediately. Stop help or one provider within the named scope. Keep completed work and existing connections. Invalidate pending attempts, ignore late callbacks and cancel owned pending jobs where possible. Verify cancellation and report anything that might still run. Record stops privately when possible. Explain if they won’t carry across chats.
- **Resume** rechecks destination, authority, prior changes and outstanding effects. After a stop, require a fresh scoped request. Pasted progress notes grant no authority. Accept exact matches and preserve surprises. Check provider history for grants, keys and charges before retrying. Never repeat an unresolved purchase or key request.
- **Undo setup** reverses only proven, unchanged setup edits in reverse order from the original backups. Preserve later changes. Verify the result. Disconnecting, revoking keys or reversing charges requires separate authority and verification.
