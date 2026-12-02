from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from jarvis.integrations.gmail import get_gmail_toolkit


def get_agent ():
    model = ChatOpenAI (
        model = "gpt-5-nano"
    )

    toolkit = get_gmail_toolkit ()

    allowed_tools = {
        "search_gmail",
        "get_gmail_message",
        "get_gmail_thread"
    }

    tools = [
        tool for tool in toolkit.get_tools ()
        if tool.name in allowed_tools
    ]

    agent = create_agent (
        model = model,
        tools = tools,
        system_prompt = (
            "You are Jarvis, a helpful AI assistant. "
            "You can search and retrieve Gmail messages. "
            "Use the available Gmail tools when necessary. "
            "Never claim to have accessed emails unless "
            "you have actually retrieved them."
        )
    )

    return agent