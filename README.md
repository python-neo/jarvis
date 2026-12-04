# Jarvis

Jarvis is an AI assistant that helps you work with your email and turn
conversations into useful answers and next steps.

> **Project status:** Jarvis is under active development. It currently offers
> an interactive terminal assistant with read-only Gmail search and retrieval.
> Google Chat, Calendar, and persistent to-do integrations are not implemented.

## What it can do

- Answer prompts in an interactive terminal session
- Search Gmail and retrieve matching messages and threads
- Use the conversation history during the current session
- Use OpenAI's `gpt-5-nano` model to respond to prompts
- Ask for your approval before each Gmail tool call

Jarvis currently has read-only Gmail access. It cannot send, delete, or modify
email. Gmail access is limited to the `gmail.readonly` OAuth scope and the
search and retrieval tools exposed to the agent. Before a tool runs, Jarvis
shows its name and arguments and asks you to approve or reject it. Requests
are rejected by default if you decline or do not approve them.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key
- A Google Cloud project with the Gmail API enabled
- Google OAuth desktop-app credentials for that project

## Installation and setup

Clone the repository and install its dependencies:

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync
```

Add your OpenAI API key to a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

To configure Gmail:

1. Enable the Gmail API in your Google Cloud project.
2. Create an OAuth client ID for a desktop application and download its JSON
   file.
3. Create a `credentials` directory in the project root.
4. Save the downloaded file as `credentials/credentials.json`.
5. On first launch, complete the Google OAuth consent flow and grant the
   requested read-only Gmail access.

Jarvis stores the resulting OAuth token at `credentials/token.json`. The
`credentials` directory and `.env` file are excluded from Git. Never commit or
share these files, API keys, OAuth client secrets, or tokens.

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
```

Type `exit` or `quit` to end the session. Conversation history is kept for the
current run using in-memory state and is not saved between runs. Before
retrieving Gmail data, review the tool name and arguments in the approval
prompt.

## Privacy and access

Jarvis reads Gmail messages only when needed to answer a prompt. Retrieved
message content is included in requests to the configured OpenAI model so it
can generate a response. Review the data-handling terms of the services you
use and avoid connecting accounts containing information you do not want
processed by those services.

OAuth credentials and tokens are stored locally in the ignored `credentials`
directory. Keep that directory private and revoke Jarvis's Google access from
your Google Account if you no longer want it to access Gmail.

## Project structure

```text
src/
  jarvis/
    agent.py                 # Agent and allowed Gmail tools
    main.py                  # Terminal interface and tool approvals
    PROMPT.md                # Agent system instructions
    integrations/
      gmail.py               # Gmail OAuth and toolkit setup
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

Potential future work includes Google Chat and Calendar integrations,
cross-source summaries, and persistent to-do lists. These features are not
available yet.

## License

Jarvis is licensed under the
[GNU General Public License v3.0](LICENSE.md).
