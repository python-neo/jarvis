# Jarvis

Jarvis is an AI productivity agent that turns work across email, chat, and
calendars into clear summaries and actionable plans.

> **Project status:** Jarvis is in active early development. The current
> release provides an interactive terminal chat assistant powered by OpenAI.
> Gmail, Google Chat, Calendar, and to-do integrations are planned and are
> not yet implemented.

## Vision

Jarvis is intended to help you:

- Read and summarize email and chat activity
- Identify decisions, deadlines, follow-ups, and unresolved questions
- Produce a focused to-do list from your work
- Suggest calendar updates and prioritize upcoming meetings
- Answer questions about your day from information you explicitly connect

The agent will keep data access and actions transparent and request approval
before performing meaningful writes or external actions.

## Current features

- Interactive terminal prompt
- OpenAI `gpt-5-nano` chat responses through LangChain
- Rich terminal formatting
- Loading of configuration from a local `.env` file
- Graceful handling of interrupted sessions and API errors

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Installation

Clone the repository and install it in an isolated environment:

```powershell
git clone https://github.com/python-neo/jarvis.git
cd jarvis
uv sync
```

Create a `.env` file in the project root:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Never commit `.env` or share API keys in issues, pull requests, logs, or
screenshots.

## Usage

Start Jarvis from the project environment:

```powershell
uv run jarvis
```

You can then type a prompt at the `>` prompt. Press `Ctrl+C` to exit.

Example session:

```text
> Summarize this: The design review is Friday. We chose the smaller plan.
The design review is Friday. The team chose a smaller plan.

> Turn this into a checklist: Email Priya and prepare the demo.
- [ ] Email Priya
- [ ] Prepare the demo
```

You can also run the module entry point while developing:

```powershell
uv run python -m jarvis.main
```

## Project structure

```text
src/
  jarvis/
    __init__.py  # Package version
    main.py      # Terminal interface and model setup
pyproject.toml # Package and dependency configuration
uv.lock        # Reproducible dependency lock file
```

## Roadmap

Planned work includes:

- Gmail and Google Workspace OAuth
- Google Chat history and message summaries
- Google Calendar integration
- Persistent tasks and priorities
- Cross-source action extraction
- Daily and weekly briefings
- Explicit approval for agent-initiated writes

Integrations require additional credentials and permissions.
Implementations should be opt-in and minimize access to the minimum data
needed.

## Development

Install development dependencies and run the linter:

```powershell
uv sync --extra dev
uv run ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, contribution, and pull
request guidelines.

## License

Jarvis is licensed under the
[GNU General Public License v3.0](LICENSE.md).
