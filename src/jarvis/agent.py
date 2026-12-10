from pathlib import Path

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, InterruptOnConfig
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

from .integrations.calendar import get_calendar_tools
from .integrations.gmail import get_gmail_tools
from .integrations.tasks import get_tasks_tools

PROMPT_PATH = Path (__file__).parent / "PROMPT.md"


def get_system_prompt () -> str :
    """Load the system prompt from the Markdown file."""

    return PROMPT_PATH.read_text (
        encoding = "utf-8"
    )


def get_tools () :
    """Load tools from the available integrations."""

    tools = [
        *get_gmail_tools (),
        *get_calendar_tools (),
        *get_tasks_tools ()
    ]

    return tools


def get_agent (tools = None) :
    """Create and configure the Jarvis agent."""

    model = ChatOpenAI (
        model = "gpt-5-nano"
    )

    if tools is None :
        tools = get_tools ()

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