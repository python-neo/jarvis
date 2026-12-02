from dotenv import load_dotenv
from rich.console import Console
from rich.prompt import Prompt
from rich.text import Text

from jarvis.agent import get_agent

load_dotenv ()
console = Console ()


def main () -> None :
    agent = get_agent ()

    messages = []

    console.print (
        "[bold cyan]Jarvis is ready![/bold cyan]"
    )

    while True :
        user_input = Prompt.ask (
            "[bold green]>[/bold green]"
        )

        if user_input.lower () in ("exit", "quit") :
            break

        messages.append ({
            "role": "user",
            "content": user_input
        })

        response = agent.invoke ({
            "messages": messages
        })

        messages = response ["messages"]

        console.print (
            Text (
                messages [-1].content
            )
        )