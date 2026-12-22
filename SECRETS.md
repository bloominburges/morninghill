# Keep keys out of chat

Start with the simplest option that works. Never put a key in chat, a URL or a command. The owner controls master passwords, recovery and administration. Get explicit authorization before revoking access, even after a leak.

## No new keys

Use built-in tools or a trusted connector. The owner signs in privately and reviews permissions. Choose read-only access for reading. Test with public or dummy data. To stop, disconnect in the app and withdraw access at the provider.

Keep personal logins in your private password manager. For a dedicated assistant identity, use a separate owner-controlled vault. Keep [Bitwarden recovery codes](https://bitwarden.com/help/two-step-recovery-code/) offline and reset mail outside assistant access. No browser extension is necessary. You can sign in privately yourself.

## One API key

Verify isolation through documentation or dummy data. Assume files belonging to the same user are readable unless a sandbox or separate account prevents access. Check shell commands, environment variables, logs and screen tools too. Never display a real key to test this. When unsure, stay keyless.

Pause viewing and control. The owner creates a dedicated key through the [chosen provider](TOOLS.md#ask-another-model), limits permissions and spending where available, and enters it privately in protected provider or connector settings. Try one small public question and check usage. Revoke unused keys at the provider.

## Repeated automation

Prefer an existing connector that enforces the limits you need. MCP lets an assistant call tools. A tool returning passwords exposes them directly. Instead, a separate trusted service called a broker can use a secret on the assistant’s behalf.

An administrator can set up search alone with [Bitwarden Secrets Manager](https://bitwarden.com/help/secrets-manager-overview/).

1. Store the search key in its own project. Give one [machine account](https://bitwarden.com/help/machine-accounts/) **Can read** on that project alone.
2. Put its expiring [access token](https://bitwarden.com/help/access-tokens/) only in the broker’s protected settings. Keep broker files, logs and controls outside assistant access.
3. Authenticate callers, fix the destination and operation, cap spending and return only search results. Block arbitrary requests and secret retrieval.
4. Test with fake data and a mock service. Verify search succeeds, other actions and destinations fail, and no key appears in results or logs. Verify a revoked test session fails.

## If a secret slips out

Stop the job. Never use, save or repeat a pasted key. Alert the owner to revoke the exposed credential immediately at its issuer, end affected sessions, check usage and charges, and replace it privately after containment.

**Only if a Bitwarden Secrets Manager token leaked**, isolate the affected service and revoke every credential it could read. [Authenticated sessions may retain access for up to an hour](https://bitwarden.com/help/access-tokens/). From a clean device, create a new project, machine account and token. Confirm all compromised accounts, tokens, sessions and services are excluded before storing replacements there.

Remove exposed copies where possible. Check logs, chat history, commits and backups. Deletion cannot recall copies already shared. Revocation cannot undo earlier actions.
