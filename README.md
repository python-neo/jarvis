# Jarvis

Jarvis is an AI assistant for Gmail, Google Calendar, Google Tasks, web
search, and Wikipedia. It helps you find information, manage your schedule,
and keep track of tasks from an interactive terminal.

> **Project status:** Jarvis is under active development. It currently offers
> an interactive terminal assistant with Gmail, Google Calendar, Google
> Tasks, DDGS search, and Wikipedia integrations.

## What it can do

- Answer prompts in an interactive terminal session
- Search Gmail and retrieve matching messages and threads
- Create email drafts and send email
- Search, create, update, move, and delete Google Calendar events
- List, retrieve, create, update, and delete Google Tasks
- Search the web, news, images, videos, and books with DDGS
- Extract readable content from a relevant web page
- Search Wikipedia articles and retrieve article sections or full text
- Use the conversation history during the current session
- Use OpenAI's `gpt-6-luna` model to respond to prompts

Jarvis requests Gmail read, compose, and send permissions, plus Google
Calendar and Google Tasks access. It can send email and create, update, move,
or delete calendar events and tasks. It does not expose Gmail delete tools.
Before every tool call, including searches and reads, Jarvis displays the
tool name and arguments and asks you to approve or reject the call. Approval
defaults to no.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key
- A Google Cloud project with the Gmail, Google Calendar, and Google Tasks
  APIs enabled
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

1. Enable the Gmail API, Google Calendar API, and Google Tasks API in your
   Google Cloud project.
2. Create an OAuth client ID for a desktop application and download its JSON
   file.
3. Create a `credentials` directory in the project root.
4. Save the downloaded file as `credentials/credentials.json`.
5. On first launch, complete the Google OAuth consent flow and grant the
   requested Gmail, Calendar, and Tasks permissions.

Jarvis stores its OAuth token at `credentials/token.json`. The `credentials`
directory and `.env` file are excluded from Git. The CLI reads
`OPENAI_API_KEY` from the process environment; it does not automatically load
`.env`. If upgrading from an earlier version, remove the old token and
complete Google consent again to grant the Gmail, Calendar, and Tasks
permissions. Never commit or share credentials, API keys, OAuth client
secrets, or tokens.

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
> Show my incomplete tasks.
> Add "Prepare the launch notes" to my tasks.
```

Type `exit` or `quit` to end the session. Conversation history is kept for the
current run using in-memory state and is not saved between runs. Every
integration call, including searches and reads, requires approval. Review the
displayed tool and arguments before approving.

## Privacy and access

Jarvis sends prompts and retrieved email, calendar, task, or Wikipedia
content to the configured OpenAI model to generate responses. Google tools
can also send email and change calendar events or tasks after you approve
the displayed arguments. DDGS search queries are sent to external search
services, and extracted page content may be sent to the configured model.
Review the data-handling terms of the services you use and avoid connecting
accounts or searching for information you do not want processed by those
services.

OAuth credentials and tokens are stored locally in the ignored `credentials`
directory. Keep that directory private and revoke Jarvis's Google access from
your Google Account if you no longer want it to access your data.

## Project structure

```text
src/
  jarvis/
    agent.py                 # Agent setup and all integration tools
    main.py                  # Terminal interface and tool approvals
    prompts/
      core.md                # Shared agent behavior and approval policy
      gmail.md               # Gmail instructions
      calendar.md            # Google Calendar instructions
      tasks.md               # Google Tasks instructions
      ddgs.md                # DDGS search instructions
      wikipedia.md           # Wikipedia instructions
    integrations/
      g_auth.py              # Shared Google OAuth setup
      gmail.py               # Gmail tools
      calendar.py            # Google Calendar tools
      tasks.py               # Google Tasks tools
      ddgs.py                # DDGS search tools
      wikipedia.py           # Wikipedia tools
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

Potential future work includes Google Chat integration and cross-service
summaries. These features are not available yet.

## License

Jarvis is licensed under the
[GNU General Public License v3.0](LICENSE.md).
