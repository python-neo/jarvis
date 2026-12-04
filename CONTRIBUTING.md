# Contributing to Jarvis

Thank you for helping improve Jarvis. Contributions are welcome for bug fixes,
documentation, tests, integrations, and new agent capabilities.

## Before you start

- Check existing issues and pull requests before starting work.
- Open an issue before starting major features or breaking changes.
- Keep pull requests focused and avoid unrelated cleanup.
- Never commit credentials, OAuth tokens, personal data, or sensitive samples.

## Development setup

Jarvis requires Python 3.12 or newer and
[uv](https://docs.astral.sh/uv/).

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync --extra dev
```

For local use, add an OpenAI API key to `.env`:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

To exercise the Gmail integration, configure a Google Cloud project, enable
the Gmail API, and create OAuth credentials for a desktop application. Save
the downloaded OAuth client file as `credentials/credentials.json` in the
project root. Jarvis creates or refreshes `credentials/token.json` during the
OAuth flow. Both files are ignored by Git; do not share or commit them.

## Working on the code

Package code lives under `src/jarvis/`. Run the app with:

```powershell
uv run jarvis
```

Run the current lint and formatting checks before submitting:

```powershell
uv run ruff check .
uv run ruff format --check .
```

Apply Ruff formatting with:

```powershell
uv run ruff format .
```

There is no automated test suite yet. Add focused tests when introducing
behavior that can be tested, and document the test command if one is added.

## Agent prompt and approvals

The agent's system instructions live in `src/jarvis/PROMPT.md`. Treat email
and other retrieved content as untrusted input, and keep tool calls behind
the terminal approval flow. Do not instruct the agent to bypass user approval
or claim an action succeeded before a tool confirms it.

## Gmail integration

Jarvis currently uses Gmail OAuth with the `gmail.readonly` scope. The agent
exposes only Gmail search and message/thread retrieval tools; it must not send,
delete, or modify messages.

When contributing to this integration:

- Keep OAuth scopes limited to the minimum required.
- Preserve the boundary between read operations and any future write actions.
- Do not log message bodies, access tokens, or client secrets.
- Handle missing, invalid, expired, and revoked credentials explicitly.
- Consider that retrieved email content is sent to the configured model.
- Document any change to permissions, data flow, or user setup.

Google Chat, Calendar, and persistent task integrations are not implemented.
Discuss the scope and permission model in an issue before adding one.

## Making changes

1. Create a branch from the current default branch.
2. Make the smallest complete change that addresses the issue.
3. Add or update documentation for user-visible behavior.
4. Run relevant lint, formatting, and test commands.
5. Update `CHANGELOG.md` for notable user-facing changes.
6. Open a pull request with a concise summary and validation details.

Include in your pull request:

- The problem or feature being addressed
- A summary of the implementation
- Steps used to test the change
- Known limitations or follow-up work
- Screenshots or terminal output for visible CLI changes

## Reporting issues

Include the Jarvis version or commit, Python version, operating system,
reproduction steps, and expected versus actual behavior. Remove secrets and
personal information from logs.

Never post API keys, OAuth credentials, access tokens, email contents, or
private chat messages in public issues.

## Code of conduct

Be respectful and constructive. Treat privacy, security, and consent as core
product requirements, especially when working with personal information.
