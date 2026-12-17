# Jarvis

Jarvis is a local browser-based AI assistant for Gmail, Google Calendar,
Google Tasks, GitHub, web research, local files, and browser workflows. It
also connects to Weather, Context7, Wikipedia, Memory, and Sequential
Thinking through MCP servers.

> **Current version:** 0.9.0. Jarvis is under active development and offers a
> browser chat with Google services, DDGS, Weather, Context7, GitHub,
> Memory, Wikipedia, Filesystem, Playwright, and Sequential Thinking.

## What it can do

- Answer prompts in a browser-based conversation
- Search Gmail and retrieve matching messages and threads
- Create email drafts and send email
- Search, create, update, move, and delete Google Calendar events
- List, retrieve, create, update, and delete Google Tasks
- Use GitHub tools with a personal access token
- Search the web, news, images, videos, and books with DDGS
- Extract readable content from a relevant web page with DDGS
- Check current conditions, forecasts, weather summaries, and alerts
- Retrieve current, version-specific programming documentation with Context7
- Save and recall user-requested preferences with local memory
- Search Wikipedia articles and retrieve summaries, sections, and full text
- Search and read files in the dedicated `Desktop/Jarvis` folder
- Open web pages and summarize their visible content with Playwright
- Organize complex multi-step requests with Sequential Thinking
- Render assistant responses as sanitized Markdown
- Keep conversation history in memory for the current browser session
- Use OpenAI's `gpt-6-luna` model to respond to prompts

Jarvis requests Gmail read, compose, and send permissions, plus Google
Calendar and Google Tasks access. It can send email and create, update, move,
or delete calendar events and tasks. It does not expose Gmail delete tools.
Before each tool call, including searches and reads, Jarvis asks you to allow
or deny access to the relevant service. Expand **See details** to review the
tool name and arguments.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- Node.js with `npx` (used by the Weather, Context7, GitHub, Memory,
  Filesystem, Playwright, and Sequential Thinking MCP servers)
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

Create a `.env` file in the project root and add your OpenAI API key:

```dotenv
OPENAI_API_KEY=your_api_key_here
# Optional: enables Context7 documentation tools
CONTEXT7_API_KEY=your_context7_api_key_here
# Optional: enables GitHub tools
GITHUB_PERSONAL_ACCESS_TOKEN=your_github_token_here
```

Jarvis loads this file when it initializes the AI model. Alternatively, set
`OPENAI_API_KEY` in the process environment before launching Jarvis.
`CONTEXT7_API_KEY` is optional; set it in `.env` or the process environment
to enable Context7. Jarvis starts without Context7 when the key is absent.
`GITHUB_PERSONAL_ACCESS_TOKEN` is optional; set it in `.env` or the process
environment to enable GitHub tools. Jarvis starts without GitHub when the
token is absent.
Memory is stored locally in `.jarvis/memory.jsonl` and persists between
server launches. Wikipedia MCP runs with `uvx`, which is installed alongside
`uv`.
The Filesystem MCP server is limited to `Desktop/Jarvis`, which Jarvis
creates if needed. Playwright reads and interacts with browser pages when
requested; each browser tool call requires approval.

To configure Google access:

1. Enable the Gmail API, Google Calendar API, and Google Tasks API in your
   Google Cloud project.
2. Create an OAuth client ID for a desktop application and download its JSON
   file.
3. Create a `credentials` directory in the project root.
4. Save the downloaded file as `credentials/credentials.json`.
5. When you first approve a tool for a Google service, complete that
   service's OAuth consent flow.

Jarvis stores service-specific OAuth tokens in the ignored `credentials`
directory. The `.env` file is also excluded from Git. Never commit or share
credentials, API keys, OAuth client secrets, or tokens.

Google authorization is requested only after you approve a Google tool.
The first Gmail tool requests Gmail read, compose, and send permissions;
Calendar and Tasks request their respective service permissions. Other tools
for an already-authorized service reuse that service's token.
An existing `credentials/token.json` is reused when it already grants all
permissions required by that service.

## Run Jarvis

Start the local web server:

```powershell
uv run jarvis
```

Open <http://127.0.0.1:8000> in your browser. Ask Jarvis a question, for
example:

```text
Find the latest email from Alex about the project launch.
Summarize the key points in that thread.
Draft an email to Alex confirming the launch date.
What meetings do I have tomorrow?
Show my incomplete tasks.
```

Stop the server with Ctrl+C. Each page load starts a new conversation.
Conversation history is not saved after a page reload or server restart.
Every integration call, including searches and reads, requires approval.
While a request is running, Jarvis displays a brief activity status; it does
not expose private model reasoning.

## Privacy and access

Jarvis sends prompts and retrieved email, calendar, task, GitHub, weather,
Context7, memory, Wikipedia, local file, or browser content to the configured
OpenAI model to generate responses. Sequential Thinking is used to organize
complex tasks; private model reasoning is not shown in the chat.
Google tools can also send email and change calendar events or tasks after
you approve each tool call. DDGS receives search queries; weather requests
send the requested location to the Weather provider; Context7
receives library documentation queries; GitHub requests use the configured
personal access token and may read or change repository data after approval.
Memory is stored in the local `.jarvis` directory and may be sent to the
configured model when recalled. Review the data-handling terms
of the services you use and avoid connecting accounts or searching for
information you do not want processed by those services.

OAuth credentials and tokens are stored locally in the ignored `credentials`
directory. Keep that directory private and revoke Jarvis's Google access from
your Google Account if you no longer want it to access your data.

## Project structure

```text
src/
  jarvis/
    agent.py                 # Agent setup and all integration tools
    web.py                   # Local web server and chat API
    assets/                  # Site favicon and integration logos
      favicon.svg
      duckduckgo.svg
      gmail.svg
      google-calendar.svg
      google-tasks.svg
      weather.svg
      context7.svg
      github.svg
      memory.svg
      wikipedia.svg
      filesystem.svg
      playwright.svg
      sequential-thinking.svg
    portal/                  # Browser chat interface
      index.html
      portal.js
      stylesheet.css
    prompts/
      core.md                # Shared agent behavior and approval policy
      gmail.md               # Gmail instructions
      calendar.md            # Google Calendar instructions
      tasks.md               # Google Tasks instructions
      ddgs.md                # DDGS search instructions
      weather.md             # Weather instructions
      context7.md            # Context7 documentation instructions
      memory.md              # Memory instructions
      github.md              # GitHub instructions
      wikipedia.md           # Wikipedia instructions
      filesystem.md          # Filesystem instructions
      playwright.md          # Browser interaction instructions
      sequential-thinking.md # Multi-step planning guidance
    integrations/
      g_auth.py              # Shared Google OAuth setup
      lazy_tools.py          # Lazy Google service initialization
      gmail.py               # Gmail tools
      calendar.py            # Google Calendar tools
      tasks.py               # Google Tasks tools
      mcp.py                 # MCP server configuration and tool loading
pyproject.toml               # Package and dependency configuration
uv.lock                      # Locked dependency versions
```

## Development

Install development dependencies and run Ruff:

```powershell
uv sync --extra dev
uv run ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and pull request
guidelines.

## License

Jarvis is licensed under the
[GNU General Public License v3.0](LICENSE.md).
