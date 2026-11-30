from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import APIError
from rich.console import Console
from rich.prompt import Prompt

console = Console ()

load_dotenv ()

model = ChatOpenAI (
    model = "gpt-5-nano",
    temperature = 0.4
)


def prompt (prompt_string : str) :
    return model.invoke (prompt_string)


def main () -> None :
    while True :
        try :
            _prompt = Prompt.ask ("[bold green]>[/bold green]")

            response = prompt (_prompt)

            console.print (
                response.content,
                style = "cyan"
            )

        except KeyboardInterrupt :
            break

        except APIError as error :
            console.print (
                f"Error: {error}",
                style = "bold red"
            )

    console.print ("Goodbye!", style = "bold yellow")