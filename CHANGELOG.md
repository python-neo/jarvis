# Changelog

All notable changes to this project will be documented in this file.

The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.10.0] - 2026-12-17

### Added

- Added Filesystem, Playwright, and Sequential Thinking MCP tools with
  service-specific agent guidance, approval labels, and UI logos.
- Added starter workflows for searching the Jarvis files folder and reading
  a webpage.

### Changed

- Replaced the built-in Wikipedia integration with the Wikipedia MCP server
  and updated its research guidance.
- Removed the unused `wikipedia-api` Python dependency.

## [0.9.0] - 2026-12-16

### Added

- Added optional GitHub MCP tools, enabled with
  `GITHUB_PERSONAL_ACCESS_TOKEN`.
- Added persistent local Memory tools and guidance. Memory data is stored in
  `.jarvis/memory.jsonl` and is used only when requested.
- Added GitHub and Memory approval cards with service logos and activity
  statuses.

### Changed

- Consolidated DDGS, Weather, GitHub, Context7, and Memory server setup in
  `integrations/mcp.py`.
- Added GitHub and Memory prompts and documented their setup and data storage.
- Use independent MCP client connections to avoid proxy session reuse across
  concurrent requests.

## [0.8.0] - 2026-12-15

### Added

- Added Weather tools for current conditions, forecasts, summaries, and
  alerts.
- Added optional Context7 tools for current, version-specific library
  documentation. Set `CONTEXT7_API_KEY` to enable them.
- Added integration-aware approval cards and activity statuses for Weather
  and Context7.

### Changed

- Run agent and web chat operations asynchronously to support MCP tool
  discovery and invocation.
- Run DDGS search and page extraction through its MCP server.
- Require Node.js with `npx` for the Weather and Context7 MCP servers.

## [0.7.1] - 2026-12-14

### Added

- Added request activity statuses without exposing private model reasoning.
- Added lazy, per-service Google authorization.

### Changed

- Load the project-root `.env` file when initializing the AI model.
- Initialize the agent before serving the portal without triggering Google
  consent until an approved tool needs that service.
- Request all required Gmail scopes when the first Gmail tool is approved;
  Calendar and Tasks keep separate service scopes and tokens.
- Return DDGS no-result and service errors to the agent as tool results.

## [0.7.0] - 2026-12-13

### Added

- Added a browser chat with sanitized Markdown responses and per-call service
  approvals.
- Added expandable tool names and arguments to approval cards.
- Restored suggestion panels to the welcome screen.

### Changed

- Replaced the terminal CLI with a browser app started by `uv run jarvis`.
- Moved portal files and all SVG assets into the `jarvis` package.

## [0.6.0] - 2026-12-13

### Added

- Added Wikipedia article, section, and full-content tools.
- Added DDGS web, news, image, video, book, and page-extraction tools.
- Split agent instructions into shared and integration-specific prompt files.

### Changed

- Updated terminal output to render text blocks from structured responses.
- Updated the configured model to `gpt-6-luna`.

## [0.5.0] - 2026-12-10

### Added

- Added Google Tasks tools to list, retrieve, create, update, and delete
  tasks.
- Added shared Google OAuth credentials for Gmail, Calendar, and Tasks.
- Added explicit safe defaults and clearer action guidance for the agent.

### Changed

- Require approval for every tool call, including read-only calls.
- Keep the terminal session running and report an error when an integration
  request fails.
- Use a typed LangGraph configuration for the terminal conversation.

## [0.4.0] - 2026-12-06

### Added

- Added Google Calendar tools to search, create, update, move, and delete
  events.
- Added Gmail draft creation and email sending.
- Added approval prompts for Gmail and Calendar tool calls.
- Added separate Google OAuth token storage for Calendar.

### Changed

- Expanded Gmail OAuth permissions to include compose and send, and added
  the Google Calendar scope.

## [0.3.0] - 2026-12-04

### Added

- Added human approval for Gmail tool calls, displaying the tool name and
  arguments before execution.
- Added editable system instructions in `src/jarvis/PROMPT.md`.
- Added in-memory conversation state for the duration of a run.

### Changed

- Updated the terminal interaction and added graceful handling of Ctrl+C.

## [0.2.0] - 2026-12-02

### Added

- Added an interactive agent with read-only Gmail search and retrieval.
- Added Google OAuth setup for Gmail access.

## [0.1.0] - 2026-11-30

### Added

- Basic AI prompting

[Unreleased]: https://github.com/python-neo/jarvis/compare/v0.10.0...HEAD
[0.10.0]: https://github.com/python-neo/jarvis/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/python-neo/jarvis/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/python-neo/jarvis/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/python-neo/jarvis/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/python-neo/jarvis/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/python-neo/jarvis/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/python-neo/jarvis/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/python-neo/jarvis/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/python-neo/jarvis/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/python-neo/jarvis/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/python-neo/jarvis/releases/tag/v0.1.0
