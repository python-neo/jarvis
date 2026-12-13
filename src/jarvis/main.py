import json

from langchain_core.runnables.config import RunnableConfig
from langgraph.types import Command
from rich.console import Console
from rich.prompt import Confirm, Prompt
from rich.text import Text

from jarvis.agent import get_agent

console = Console ()


def review_tool_calls (result, agent, config):
    """Ask the user to approve or reject pending tool calls."""

    while interrupts := result.get ("__interrupt__", ()) :
        interrupt = interrupts [0]
        action_requests = interrupt.value ["action_requests"]

        decisions = []

        for action in action_requests :
            console.print ()
            console.print (
                Text (f"Tool: {action ['name']}")
            )

            console.print (
                Text ("Arguments:")
            )

            console.print (
                Text (
                    json.dumps (
                        action ["args"],
                        indent = 4,
                        ensure_ascii = False
                    )
                )
            )

            approved = Confirm.ask (
                "Approve this tool call?",
                default = False
            )

            if approved :
                decisions.append ({
                    "type": "approve"
                })
            else :
                decisions.append ({
                    "type": "reject",
                    "message": (
                        "The user rejected this tool call. "
                        "Do not retry unless explicitly asked."
                    )
                })

        result = agent.invoke (
            Command (
                resume = {
                    "decisions": decisions
                }
            ),
            config = config
        )

    return result


def main () -> None :
    agent = get_agent ()

    config = RunnableConfig (
        configurable = {
            "thread_id": "jarvis-terminal"
        }
    )

    console.print ()
    console.print (
        Text ("Jarvis is ready!")
    )
    console.print (
        Text ("Type 'exit' or 'quit' to close Jarvis.")
    )
    console.print ()

    while True :
        try :
            user_input = Prompt.ask (">")

            if user_input.lower () in ("exit", "quit") :
                break

            if not user_input.strip () :
                continue

            try :
                result = agent.invoke (
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": user_input
                            }
                        ]
                    },
                    config = config
                )

                result = review_tool_calls (
                    result,
                    agent,
                    config
                )

            except Exception as error :  # noqa: BLE001
                console.print (
                    Text (
                        f"Request failed: {error}",
                        style = "bold red"
                    )
                )
                continue

            response = result ["messages"] [-1]

            console.print ()

            if isinstance (response.content, str) :
                console.print (
                    Text (response.content)
                )
            else :
                for block in response.content :
                    if isinstance (block, dict) :
                        if block.get ("type") == "text" :
                            console.print (
                                Text (block.get ("text", ""))
                            )
                    else :
                        console.print (
                            Text (str (block))
                        )

            console.print ()

        except KeyboardInterrupt :
            console.print ()
            console.print (
                Text ("Jarvis shutting down.")
            )
            break


if __name__ == "__main__" :
    main ()