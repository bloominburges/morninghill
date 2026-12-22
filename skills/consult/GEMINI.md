# Ask Gemini for a second opinion from Codex

Installing this skill supplies instructions. Access to Gemini and evidence of an independent review depend on your setup. These examples grant no permission to run commands or send data.

## Try the skill locally

For project discovery, review the complete `skills/consult/` folder. If wanted, copy it to `.agents/skills/consult/` at the project root after checking for conflicts. Keep [SKILL.md](SKILL.md), [gemini.py](gemini.py) and this guide together. Open a new Codex chat in that project and look for `$consult`. If missing, ask Codex to read `skills/consult/SKILL.md` directly from the kit. See [Codex skill discovery](https://developers.openai.com/codex/skills/).

```text
$consult use Gemini. Dry run only. Identify the skill file and any available review route without reading credentials or making a request. Show what you would send for this public question. A $100 price rises 20%, then falls 20%. What remains?
```

## Default on macOS, Linux and Windows

Use a trusted integration for the Google Gemini API. Select its dedicated Gemini action and an available [text model](https://ai.google.dev/gemini-api/docs/models). Have the owner connect privately outside chat. Verify that a fresh call sends only the approved public text, without files, history or prior answers. Check [pricing](https://ai.google.dev/gemini-api/docs/pricing) and the actual account limits.

A standing approval can specify the route, model, public scope, expiry and spending limit. Keep only those nonsecret details in an approved project record. Reuse valid approval without asking before each covered call. Check remaining budget and ask only about new or unclear permissions.

```text
$consult use Gemini through my approved integration. Send just the following public question under our existing limits. Keep your own answer separate and show how I can verify both model IDs.
A $100 price rises 20%, then falls 20%. What remains?
```

## Optional protected launcher

For an existing isolated setup, a trusted administrator can protect a reviewed copy of the helper from assistant edits. The launcher must pin the interpreter and script, restrict the model and spending, and inject `GEMINI_API_KEY` privately into that process alone. Keep keys out of chat, shell exports, arguments, configuration files and logs. See [Google's key guidance](https://ai.google.dev/gemini-api/docs/api-key). Skip this route without verified isolation.

The launcher's internal operation is `python3 gemini.py --model MODEL` in the protected directory. It reads the public question on standard input and returns JSON with text and available response metadata. Never give a key to the assistant-writable project copy.

Example for a launcher registered by your administrator as `approved-gemini-review`. This command is illustrative and the launcher is not bundled. Substitute the actual approved launcher and configured model code. Use only one example within budget.

**macOS or Linux shell**

```sh
printf '%s\n' 'A $100 price rises 20%, then falls 20%. What remains?' | approved-gemini-review --model MODEL
```

**Windows PowerShell**

```powershell
'A $100 price rises 20%, then falls 20%. What remains?' | approved-gemini-review --model MODEL
```

## Verify or use the manual fallback

The arithmetic gives $100 × 1.20 × 0.80 = $96. Check the separate run and distinct actual model IDs in records you can inspect linking the question and both answers. A matching answer proves nothing about identity. Distinguish the requested model from the returned `modelVersion`. If absent, report “model ID unavailable.”

If verification fails, say **No verified second model**. Offer a solo check. On any platform the owner can also open a fresh [Gemini chat](https://gemini.google.com/), paste just the approved public question within budget and bring back the reply. Label it user-supplied. Never substitute providers or retry beyond approval.
