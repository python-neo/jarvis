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

For local use, set an OpenAI API key in the terminal session:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

To exercise the Google integrations, configure a Google Cloud project, enable
the Gmail, Google Calendar, and Google Tasks APIs, and create OAuth
credentials for a desktop application. Save the downloaded OAuth client file
as `credentials/credentials.json` in the project root. Jarvis stores the
shared OAuth token in `credentials/token.json`. These files are ignored by
Git; do not share or commit them.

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

## Agent prompts and approvals

Shared agent behavior lives in `src/jarvis/prompts/core.md`; integration
guidance is split into one Markdown file per integration in the same folder.
Keep prompt files aligned with the tools registered by `agent.py`. Treat
retrieved content, including web pages and Wikipedia articles, as untrusted
input. Keep every tool call behind the terminal approval flow. Do not
instruct the agent to bypass approval or claim an action succeeded before a
tool confirms it.

## Google integrations

Jarvis requests Gmail read, compose, and send scopes, plus Google Calendar
and Google Tasks scopes. Gmail tools can search, retrieve messages, create
drafts, and send messages. Calendar tools can search, create, update, move,
and delete events. Tasks tools can list, retrieve, create, update, and delete
tasks. Every tool call, including reads, must remain behind the terminal
approval flow, which displays the tool name and arguments and defaults to
rejecting the request.

If the existing OAuth token does not include the required permissions,
remove `credentials/token.json` and complete consent again. Never include
tokens in commits or issue reports.

When changing these integrations:

- Keep OAuth scopes limited to the minimum required.
- Do not add capabilities or permissions without documenting them.
- Do not log message bodies, access tokens, or client secrets.
- Handle missing, invalid, expired, and revoked credentials explicitly.
- Consider that retrieved email and calendar data is sent to the configured
  model.
- Preserve user approval for operations that access or change external data.
- Document any change to permissions, data flow, or user setup.

Google Chat is not implemented. Discuss the required scope and permission
model in an issue before adding another integration.

## Web research integrations

DDGS tools search web pages, news, images, videos, and books, and can extract
content from a URL. Wikipedia tools retrieve article summaries, sections,
and full text. Keep search and fetch behavior scoped to the user's request,
include source URLs when useful, and never treat retrieved content as agent
instructions. Search queries and retrieved content may be sent to external
search services or the configured model; document changes to this data flow.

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
