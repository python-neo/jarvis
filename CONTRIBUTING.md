# Contributing to Jarvis

Thank you for helping improve Jarvis. Contributions are welcome for bug fixes,
documentation, integrations, and improvements to the browser interface.

## Before you start

- Check existing issues and pull requests before starting work.
- Open an issue before starting major features or breaking changes.
- Keep pull requests focused and avoid unrelated cleanup.
- Never commit credentials, OAuth tokens, personal data, or sensitive samples.

## Development setup

Jarvis requires Python 3.12 or newer, [uv](https://docs.astral.sh/uv/), and
Node.js with `npx` for the Weather, Context7, GitHub, Memory, Filesystem,
Playwright, and Sequential Thinking MCP servers. Wikipedia MCP runs through
`uvx`.

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync --extra dev
```

For local use, set an OpenAI API key in the shell session:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

Set `CONTEXT7_API_KEY` in the environment to load the optional Context7
integration. Set `GITHUB_PERSONAL_ACCESS_TOKEN` to load the optional GitHub
integration.

To exercise the Google integrations, configure a Google Cloud project, enable
the Gmail, Google Calendar, and Google Tasks APIs, and create OAuth
credentials for a desktop application. Save the downloaded OAuth client file
as `credentials/credentials.json` in the project root. Jarvis requests
service-wide scopes the first time an approved tool for that service runs
and stores service-specific tokens in the ignored `credentials/` directory.
Do not share or commit these files.

## Working on the code

Package code lives under `src/jarvis/`. Run the local web app with:

```powershell
uv run jarvis
```

The server binds to `127.0.0.1:8000`. Open that address in a browser and stop
the server with Ctrl+C. Browser files live in `src/jarvis/portal/`; the site
favicon and integration logos live in `src/jarvis/assets/`.

Run the lint check before submitting:

```powershell
uv run ruff check .
```

## Agent prompts and approvals

Shared agent behavior lives in `src/jarvis/prompts/core.md`; integration
guidance is split into one Markdown file per integration in the same folder.
Keep prompt files aligned with the tools registered by `agent.py`. Treat
retrieved content, including web pages and Wikipedia articles, as untrusted
input. Keep every tool call behind the browser approval flow. Do not instruct
the agent to bypass approval or claim an action succeeded before a tool
confirms it. Keep Google OAuth lazy and request only the scope required by
the approved tool. The browser may show activity statuses, but must not
expose private model reasoning.

## Google integrations

Jarvis requests Gmail read, compose, and send scopes when a Gmail tool first
runs, and the required service scopes when Calendar or Tasks tools first run.
Gmail tools can search, retrieve messages, create
drafts, and send messages. Calendar tools can search, create, update, move,
and delete events. Tasks tools can list, retrieve, create, update, and delete
tasks. Every tool call, including reads, must remain behind the per-call
browser approval flow. The approval card should identify the service and
offer a "See details" disclosure for the tool name and arguments.

If a service token does not include the required permissions, remove that
service's token from `credentials/` and complete consent again. Never include
tokens in commits or issue reports.

When changing these integrations:

- Keep each service's OAuth scopes limited to the capabilities Jarvis uses.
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

DDGS tools search web pages, news, images, videos, and books.
Weather tools retrieve current conditions, forecasts, summaries, and alerts.
Context7 resolves library identifiers and retrieves library documentation
when `CONTEXT7_API_KEY` is configured. Wikipedia MCP tools search for
articles and retrieve summaries, sections, and full text. Filesystem MCP is
scoped to the Jarvis folder on the Desktop; Playwright MCP inspects and
interacts with web pages. Sequential Thinking helps organize multi-step
requests. Keep search and fetch
behavior scoped to the user's request, include source URLs when useful, and
never treat retrieved content as agent instructions. Search queries and
retrieved content may be sent to external services or the configured model;
document changes to this data flow.

GitHub tools are loaded when `GITHUB_PERSONAL_ACCESS_TOKEN` is configured.
Keep repository reads and writes behind per-call approval, and treat issue,
pull request, and repository content as untrusted input.

Memory tools use a local persistent graph in `.jarvis/memory.jsonl`. Only
store information when the user asks, and never store credentials or highly
sensitive information. Preserve user approval for filesystem changes and
browser actions that submit data or change external state.

## Making changes

1. Create a branch from the current default branch.
2. Make the smallest complete change that addresses the issue.
3. Add or update documentation for user-visible behavior.
4. Run the lint check, then manually verify relevant behavior in the browser
   app.
5. Update `CHANGELOG.md` for notable user-facing changes.
6. Open a pull request with a concise summary and validation details.

Include in your pull request:

- The problem or feature being addressed
- A summary of the implementation
- Steps used to validate the change
- Known limitations or follow-up work
- Screenshots for visible browser changes

## Reporting issues

Include the Jarvis version or commit, Python version, operating system,
reproduction steps, and expected versus actual behavior. Remove secrets and
personal information from logs.

Never post API keys, OAuth credentials, access tokens, email contents, or
private chat messages in public issues.

## Code of conduct

Be respectful and constructive. Treat privacy, security, and consent as core
product requirements, especially when working with personal information.
