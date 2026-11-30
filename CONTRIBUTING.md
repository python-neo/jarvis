# Contributing to Jarvis

Thank you for helping improve Jarvis. Contributions are welcome for bug fixes,
documentation, tests, integrations, and new agent capabilities.

## Before you start

- Check existing issues and pull requests before starting work.
- Open an issue first for major features or breaking changes so the approach
  can be discussed.
- Keep pull requests focused; unrelated cleanup should be submitted separately.
- Do not commit credentials, OAuth tokens, personal data, or sensitive sample
  information.

## Development setup

Jarvis requires Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync --extra dev
```

Create a local `.env` file:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

The `.env` file is excluded from Git. Use a development API key when possible
and never expose it in source files or screenshots.

## Working on the code

Jarvis uses a `src` layout. Package code belongs under `src/jarvis/`.

Run the agent locally:

```powershell
uv run jarvis
```

Run source files directly with:

```powershell
uv run python -m jarvis.main
```

Before submitting a change, run:

```powershell
uv run ruff check .
uv run ruff format --check .
```

If Ruff finds formatting changes, apply them with:

```powershell
uv run ruff format .
```

There is no test suite yet. When adding behavior that can be automated, add
focused tests and update this guide if the project adopts a test command.

## Making changes

1. Create a branch from the current default branch.
2. Make the smallest complete change that addresses the issue.
3. Add or update documentation for user-visible behavior.
4. Run the relevant lint and formatting checks.
5. Update `CHANGELOG.md` for notable user-facing changes when appropriate.
6. Open a pull request with a concise summary and testing details.

For pull requests, include:

- The problem or feature being addressed
- A summary of implementation changes
- Steps to test the change
- Known limitations or follow-up work
- Screenshots or terminal output for visible CLI changes

## Google integrations

Gmail, Google Chat, and Google Calendar are not implemented yet. Integration
proposals should include:

- The exact Google APIs and scopes required
- The minimum data needed
- An explicit user consent and approval flow
- Handling for OAuth tokens and token refresh
- Behavior for denied, missing, expired, or revoked access
- Data retention and privacy considerations
- A clear boundary between reads and write actions

Prefer least-privilege scopes and design writes to require explicit
confirmation.

## Pull request review

Reviewers will check:

- Correctness and compatibility with Python 3.12+
- Clear and maintainable code
- Dependency changes in `pyproject.toml` and `uv.lock`
- No exposed secrets or private data
- Appropriate error handling
- Documentation updates for behavior changes

## Reporting issues

Include:

- Jarvis version or commit
- Python version
- Operating system
- Reproduction steps
- Expected and actual behavior
- Relevant logs with secrets and personal data removed

Do not post API keys, OAuth credentials, access tokens, email contents, or
private chat messages in public issues.

## Code of conduct

Be respectful and constructive. Treat security, privacy, and consent as core
product requirements, especially when working with personal information.
