
import asyncio
import logging
import threading
from collections.abc import Callable
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Literal
from uuid import UUID

import nh3
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.runnables.config import RunnableConfig
from langgraph.types import Command
from markdown_it import MarkdownIt
from pydantic import BaseModel, Field

from .agent import MissingOpenAIAPIKeyError, get_agent

LOGGER = logging.getLogger (__name__)
PACKAGE_DIR = Path (__file__).resolve ().parent
PORTAL_DIR = PACKAGE_DIR / "portal"
ASSETS_DIR = PACKAGE_DIR / "assets"

REJECTION_MESSAGE = (
    "The user rejected this tool call. Do not retry unless explicitly asked."
)

MARKDOWN_PARSER = MarkdownIt (
    "default",
    {
        "html": False,
        "linkify": False
    }
)

MARKDOWN_TAGS = {
    "a", "blockquote", "br", "code", "del", "em", "s",
    "h1", "h2", "h3", "h4", "h5", "h6",
    "hr", "li", "ol", "p", "pre", "strong",
    "table", "tbody", "td", "th", "thead", "tr", "ul"
}

MARKDOWN_ATTRIBUTES = {
    "a": {"href", "title"},
    "code": {"class"},
    "pre": {"class"},
    "td": {"align"},
    "th": {"align"}
}


class ChatRequest (BaseModel) :
    thread_id : UUID
    message : str = Field (min_length = 1, max_length = 20000)


class ToolDecision (BaseModel) :
    type : Literal ["approve", "reject"]


class ApprovalRequest (BaseModel) :
    thread_id : UUID
    decisions : list [ToolDecision] = Field (
        min_length = 1,
        max_length = 20
    )


class ToolApproval (BaseModel) :
    name : str
    service : str
    args : dict [str, Any]


class ChatResponse (BaseModel) :
    status : Literal ["response", "approval_required"]
    response : str | None = None
    response_html : str | None = None
    requests : list [ToolApproval] = Field (default_factory = list)


class PendingApprovalError (Exception) :
    pass


class InvalidApprovalError (Exception) :
    pass


class ChatProgressHandler (BaseCallbackHandler) :
    def __init__ (self, update_status : Callable [[str], None]) -> None :
        self.update_status = update_status

    def on_llm_start (
        self,
        serialized : dict [str, Any],
        prompts : list [str],
        **kwargs : Any
    ) -> None :
        self.update_status ("Thinking...")

    def on_tool_start (
        self,
        serialized : dict [str, Any],
        input_str : str,
        **kwargs : Any
    ) -> None :
        tool_name = serialized.get ("name", "tool")
        service = _service_for_tool (tool_name)

        status = {
            "Gmail": "Working with Gmail...",
            "Google Calendar": "Working with Google Calendar...",
            "Google Tasks": "Working with Google Tasks...",
            "Weather": "Checking the weather...",
            "GitHub": "Working with GitHub...",
            "Memory": "Checking saved memory...",
            "Wikipedia": "Searching Wikipedia...",
            "Web search": "Searching the web...",
            "Context7": "Looking up current library documentation...",
            "Filesystem": "Working with files in Jarvis...",
            "Playwright": "Using the browser...",
            "Sequential thinking": "Organizing the steps..."
        }.get (service, "Using a tool...")

        self.update_status (status)


def _message_text (content : Any) -> str :
    if isinstance (content, str) :
        return content

    if isinstance (content, list) :
        return "\n".join (
            block ["text"]
            if isinstance (block, dict) and isinstance (block.get ("text"), str)
            else str (block)
            for block in content
            if isinstance (block, str)
            or (
                isinstance (block, dict)
                and block.get ("type") == "text"
                and isinstance (block.get ("text"), str)
            )
        )

    return str (content)


def _render_markdown (content : str) -> str :
    return nh3.clean (
        MARKDOWN_PARSER.render (content),
        tags = MARKDOWN_TAGS,
        attributes = MARKDOWN_ATTRIBUTES,
        url_schemes = {"http", "https", "mailto", "tel"}
    ).strip ()


def _service_for_tool (tool_name : str) -> str :
    normalized_name = tool_name.casefold ()

    if "gmail" in normalized_name or "email" in normalized_name :
        return "Gmail"

    if (
        "calendar" in normalized_name
        or "event" in normalized_name
        or normalized_name == "get_current_datetime"
    ) :
        return "Google Calendar"

    if "task" in normalized_name :
        return "Google Tasks"

    if "weather" in normalized_name :
        return "Weather"

    if "github" in normalized_name :
        return "GitHub"

    if "memory" in normalized_name or normalized_name in {
        "create_entities",
        "create_relations",
        "add_observations",
        "delete_entities",
        "delete_observations",
        "delete_relations",
        "read_graph",
        "search_nodes",
        "open_nodes"
    } :
        return "Memory"

    if "wikipedia" in normalized_name or normalized_name in {
        "search_wikipedia", "get_article", "get_summary", "get_sections",
        "get_links", "get_coordinates", "get_related_topics",
        "get_page_content", "get_page_section"
    } :
        return "Wikipedia"

    if "ddgs" in normalized_name :
        return "Web search"

    if "context7" in normalized_name or normalized_name in {
        "resolve-library-id",
        "query-docs"
    } :
        return "Context7"

    if "filesystem" in normalized_name or normalized_name in {
        "read_file", "read_text_file", "read_multiple_files",
        "write_file", "edit_file", "list_directory", "directory_tree",
        "search_files", "get_file_info", "create_directory",
        "move_file", "copy_file", "append_file", "delete_file",
        "read_media_file"
    } :
        return "Filesystem"

    if (
        "playwright" in normalized_name
        or normalized_name.startswith ("browser_")
    ) :
        return "Playwright"

    if "sequential" in normalized_name or normalized_name in {
        "sequentialthinking", "sequential_thinking"
    } :
        return "Sequential thinking"

    return "this service"


def _response_from_result (
    result : dict [str, Any],
    thread_id : str,
    pending_requests : dict [str, int]
) -> ChatResponse :
    interrupts = result.get ("__interrupt__", ())

    if interrupts :
        requests = []

        for interrupt in interrupts :
            value = interrupt.value

            if not isinstance (value, dict) :
                raise TypeError ("Unexpected tool approval request.")

            actions = value.get ("action_requests")

            if not isinstance (actions, (list, tuple)) :
                raise TypeError ("Tool approval request has no action list.")

            for action in actions :
                if not isinstance (action, dict) :
                    raise TypeError ("Unexpected tool approval action.")

                requests.append (
                    ToolApproval (
                        name = action ["name"],
                        service = _service_for_tool (action ["name"]),
                        args = action ["args"]
                    )
                )

        if not requests :
            raise RuntimeError ("Tool approval request contains no actions.")

        pending_requests [thread_id] = len (requests)

        return ChatResponse (
            status = "approval_required",
            requests = requests
        )

    pending_requests.pop (thread_id, None)
    response = result ["messages"] [-1]
    response_text = _message_text (response.content)

    return ChatResponse (
        status = "response",
        response = response_text,
        response_html = _render_markdown (response_text)
    )


def create_app (
    agent_factory : Callable [[], Any] = get_agent
) -> FastAPI :

    agent_instance = None
    agent_lock = asyncio.Lock ()

    session_locks : dict [str, asyncio.Lock] = {}
    session_locks_lock = threading.Lock ()

    pending_requests : dict [str, int] = {}
    progress_by_thread : dict [str, str] = {}

    def get_session_lock (thread_id : str) -> asyncio.Lock :
        with session_locks_lock :
            if thread_id not in session_locks :
                session_locks [thread_id] = asyncio.Lock ()

            return session_locks [thread_id]

    async def get_agent_instance () -> Any :
        nonlocal agent_instance

        if agent_instance is None :
            async with agent_lock :
                if agent_instance is None :
                    agent_instance = await agent_factory ()

        return agent_instance

    @asynccontextmanager
    async def lifespan (_app : FastAPI) :
        await get_agent_instance ()
        yield

    app = FastAPI (
        title = "Jarvis",
        lifespan = lifespan
    )

    app.mount (
        "/assets",
        StaticFiles (directory = str (ASSETS_DIR)),
        name = "assets"
    )

    app.mount (
        "/portal",
        StaticFiles (directory = str (PORTAL_DIR)),
        name = "portal"
    )

    async def process_chat (request : ChatRequest) -> ChatResponse :
        thread_id = str (request.thread_id)

        async with get_session_lock (thread_id) :
            if thread_id in pending_requests :
                raise PendingApprovalError (
                    "Approve or reject the pending tool call before sending "
                    "another prompt."
                )

            config = RunnableConfig (
                configurable = {
                    "thread_id": thread_id
                },
                callbacks = [
                    ChatProgressHandler (
                        lambda status: progress_by_thread.__setitem__ (
                            thread_id,
                            status
                        )
                    )
                ]
            )

            agent = await get_agent_instance ()

            result = await agent.ainvoke (
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": request.message
                        }
                    ]
                },
                config = config
            )

            return _response_from_result (
                result,
                thread_id,
                pending_requests
            )

    async def process_approval (request : ApprovalRequest) -> ChatResponse :
        thread_id = str (request.thread_id)

        async with get_session_lock (thread_id) :
            expected_count = pending_requests.get (thread_id)

            if expected_count is None :
                raise PendingApprovalError (
                    "There is no pending tool approval for this conversation."
                )

            if len (request.decisions) != expected_count :
                raise InvalidApprovalError (
                    "Choose approve or reject for each pending tool call."
                )

            decisions = [
                {"type": decision.type}
                if decision.type == "approve"
                else {
                    "type": "reject",
                    "message": REJECTION_MESSAGE
                }
                for decision in request.decisions
            ]

            config = RunnableConfig (
                configurable = {
                    "thread_id": thread_id
                },
                callbacks = [
                    ChatProgressHandler (
                        lambda status: progress_by_thread.__setitem__ (
                            thread_id,
                            status
                        )
                    )
                ]
            )

            agent = await get_agent_instance ()

            result = await agent.ainvoke (
                Command (
                    resume = {
                        "decisions": decisions
                    }
                ),
                config = config
            )

            return _response_from_result (
                result,
                thread_id,
                pending_requests
            )

    @app.get ("/", include_in_schema = False)
    async def index () -> FileResponse :
        return FileResponse (PORTAL_DIR / "index.html")

    @app.get ("/api/progress/{thread_id}")
    async def progress (thread_id : UUID) -> dict [str, str | None] :
        return {
            "status": progress_by_thread.get (str (thread_id))
        }

    @app.post ("/api/chat", response_model = ChatResponse)
    async def chat (request : ChatRequest) -> ChatResponse :
        if not request.message.strip () :
            raise HTTPException (
                status_code = 422,
                detail = "Message must not be blank."
            )

        thread_id = str (request.thread_id)
        progress_by_thread [thread_id] = "Thinking..."

        try :
            return await process_chat (request)

        except PendingApprovalError as error :
            raise HTTPException (
                status_code = 409,
                detail = str (error)
            ) from error

        except MissingOpenAIAPIKeyError as error :
            raise HTTPException (
                status_code = 503,
                detail = str (error)
            ) from error

        except Exception as error :
            LOGGER.exception ("Jarvis web chat request failed.")

            raise HTTPException (
                status_code = 500,
                detail = "Jarvis could not complete the request."
            ) from error

        finally :
            progress_by_thread.pop (thread_id, None)

    @app.post ("/api/approval", response_model = ChatResponse)
    async def approval (request : ApprovalRequest) -> ChatResponse :
        thread_id = str (request.thread_id)
        progress_by_thread [thread_id] = "Using the approved tool..."

        try :
            return await process_approval (request)

        except PendingApprovalError as error :
            raise HTTPException (
                status_code = 409,
                detail = str (error)
            ) from error

        except InvalidApprovalError as error :
            raise HTTPException (
                status_code = 422,
                detail = str (error)
            ) from error

        except Exception as error :
            LOGGER.exception ("Jarvis web tool approval failed.")

            raise HTTPException (
                status_code = 500,
                detail = "Jarvis could not complete the approved tool call."
            ) from error

        finally :
            progress_by_thread.pop (thread_id, None)

    return app


app = create_app ()


def main () -> None :
    import uvicorn

    uvicorn.run (
        app,
        host = "127.0.0.1",
        port = 8000
    )
