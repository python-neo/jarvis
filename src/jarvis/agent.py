
import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, InterruptOnConfig
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

from .integrations.calendar import get_calendar_tools
from .integrations.context7 import get_context7_tools
from .integrations.ddgs import get_ddgs_tools
from .integrations.gmail import get_gmail_tools
from .integrations.tasks import get_tasks_tools
from .integrations.weather import get_weather_tools
from .integrations.wikipedia import get_wikipedia_tools

PROMPTS_DIR = Path (__file__).parent / "prompts"
PROJECT_ROOT = Path (__file__).resolve ().parents [2]


class MissingOpenAIAPIKeyError (RuntimeError) :
    pass


def get_system_prompt () -> str :
    """Load the shared system prompt and all integration prompts."""

    prompt_files = [
        PROMPTS_DIR / "core.md",
        *sorted (
            path
            for path in PROMPTS_DIR.glob ("*.md")
            if path.name != "core.md"
        )
    ]

    return "\n\n".join (
        path.read_text (encoding = "utf-8")
        for path in prompt_files
    )


async def get_tools () :
    """Load tools from the available integrations."""

    ddgs_tools, weather_tools, context7_tools = await asyncio.gather (
        get_ddgs_tools (),
        get_weather_tools (),
        get_context7_tools ()
    )

    tools = [
        *get_gmail_tools (),
        *get_calendar_tools (),
        *get_tasks_tools (),
        *get_wikipedia_tools (),
        *ddgs_tools,
        *weather_tools,
        *context7_tools
    ]

    return tools


async def get_agent (tools = None) :
    """Create and configure the Jarvis agent."""

    load_dotenv (PROJECT_ROOT / ".env")

    if not os.environ.get ("OPENAI_API_KEY") :
        raise MissingOpenAIAPIKeyError (
            "OPENAI_API_KEY is not set. Add it to the project-root .env file "
            "or set it in your environment, then restart Jarvis."
        )

    model = ChatOpenAI (
        model = "gpt-6-luna"
    )

    if tools is None :
        tools = await get_tools ()

    approval_policy : dict [str, bool | InterruptOnConfig] = {
        tool.name : True
        for tool in tools
    }

    agent = create_agent (
        model = model,
        tools = tools,
        system_prompt = get_system_prompt (),
        middleware = [
            HumanInTheLoopMiddleware (
                interrupt_on = approval_policy,
                description_prefix = (
                    "Jarvis requests permission to use a tool"
                )
            )
        ],
        checkpointer = InMemorySaver ()
    )

    return agent
