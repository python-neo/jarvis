# Jarvis

Jarvis is an AI assistant that helps you work with your email and turn
conversations and calendar events into useful answers and next steps.

> **Project status:** Jarvis is under active development. It currently offers
> an interactive terminal assistant with Gmail and Google Calendar integrations.
> Google Chat and persistent to-do integrations are not implemented.

## What it can do

- Answer prompts in an interactive terminal session
- Search Gmail and retrieve matching messages and threads
- Create email drafts and send email
- Search, create, update, move, and delete Google Calendar events
- Use the conversation history during the current session
- Use OpenAI's `gpt-5-nano` model to respond to prompts
- Ask for your approval before each Gmail or Calendar tool call

Jarvis requests Gmail `readonly`, `compose`, and `send` scopes, and the Google
Calendar `calendar` scope. These allow it to read email, create drafts, send
email, and manage calendar events. It does not expose Gmail delete tools.
Before any integration tool runs, Jarvis shows its name and arguments and asks
you to approve or reject it. Approval defaults to no.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key
- A Google Cloud project with the Gmail and Google Calendar APIs enabled
- Google OAuth desktop-app credentials for that project

## Installation and setup

Clone the repository and install its dependencies:

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync
```

Set your OpenAI API key in the terminal session before starting Jarvis:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

To configure Google access:

1. Enable the Gmail API and Google Calendar API in your Google Cloud project.
2. Create an OAuth client ID for a desktop application and download its JSON
   file.
3. Create a `credentials` directory in the project root.
4. Save the downloaded file as `credentials/credentials.json`.
5. On first launch, complete the Google OAuth consent flow and grant the
   requested Gmail and Calendar permissions.

Jarvis stores separate OAuth tokens at `credentials/token.json` for Gmail and
`credentials/calendar_token.json` for Calendar. The `credentials` directory
and `.env` file are excluded from Git. The CLI reads `OPENAI_API_KEY` from the
process environment; it does not automatically load `.env`. If upgrading
from an earlier version, you may need to remove an existing token file and
repeat Google consent to grant the new permissions. Never commit or share
credentials, API keys, OAuth client secrets, or tokens.

## Run Jarvis

Start the terminal assistant:

```powershell
uv run jarvis
```

Ask a question or request email context, for example:

```text
> Find the latest email from Alex about the project launch.
> Summarize the key points in the thread about the project launch.
> What follow-up actions are mentioned in that email?
> Draft an email to Alex confirming the launch date.
> What meetings do I have tomorrow?
> Move the project review to Friday at 2 PM.
```

Type `exit` or `quit` to end the session. Conversation history is kept for the
current run using in-memory state and is not saved between runs. Before
each Gmail or Calendar action, review the tool name and arguments in the
approval prompt.

## Privacy and access

Jarvis sends prompts and any retrieved Gmail or Calendar content to the
configured OpenAI model to generate responses. Google tools can also create or
send email and modify calendar events after you approve their displayed
arguments. Review the data-handling terms of the services you use and avoid
connecting accounts containing information you do not want processed by
those services.

OAuth credentials and tokens are stored locally in the ignored `credentials`
directory. Keep that directory private and revoke Jarvis's Google access from
your Google Account if you no longer want it to access Gmail.

## Project structure

```text
src/
  jarvis/
    agent.py                 # Agent setup and Gmail/Calendar tools
    main.py                  # Terminal interface and tool approvals
    PROMPT.md                # Agent system instructions
    integrations/
      gmail.py               # Gmail OAuth and toolkit setup
      calendar.py            # Calendar OAuth and toolkit setup
pyproject.toml               # Package and dependency configuration
uv.lock                      # Locked dependency versions
```

## Development

Install development dependencies and run Ruff:

```powershell
uv sync --extra dev
uv run ruff check .
uv run ruff format --check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and pull request
guidelines.

## Roadmap

Potential future work includes Google Chat integration, cross-source
summaries, and persistent to-do lists. These features are not available yet.

## License

Jarvis is licensed under the
[GNU General Public License v3.0](LICENSE.md).
