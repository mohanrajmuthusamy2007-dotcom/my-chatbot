from google import genai
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.markdown import Markdown
from rich.text import Text
import os

console = Console()

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    console.print("[bold red]API KEY NOT FOUND![/bold red]")
    raise SystemExit

# Gemini connection 
client = genai.Client(api_key=api_key)

# Conversation memory
previous_interaction_id = None

# Welcome heading
console.print()
console.print(
    Panel(
        "[bold bright_cyan]PYTHON AI CHATBOT[/bold bright_cyan]\n"
        "[bold white]Your Personal AI Assistant[/bold white]",
        border_style="bright_cyan",
        padding=(1, 3),
        expand=False
    )
)

# User name
name = Prompt.ask("[bold bright_yellow]Enter your name[/bold bright_yellow]")

console.print()
console.print(
    Panel(
        f"[bold green]Welcome {name}![/bold green]\n\n"
        "[bold white]Ask me anything.[/bold white]\n"
        "[yellow]Type 'exit' to quit.[/yellow]\n"
        "[yellow]Type 'clear' for new chat.[/yellow]",
        title="[bold cyan]CHATBOT READY[/bold cyan]",
        border_style="green"
    )
)

# Chat loop
while True:

    user_input = Prompt.ask(
        f"[bold bright_green]{name}[/bold bright_green]"
    ).strip()

    if user_input.lower() == "exit":
        console.print(
            Panel(
                "[bold bright_yellow]Thank you for using the chatbot![/bold bright_yellow]",
                border_style="yellow"
            )
        )
        break

    if user_input.lower() == "clear":
        previous_interaction_id = None
        console.print("[bold green]New conversation started![/bold green]")
        continue

    if not user_input:
        continue

    try:
        with console.status(
            "[bold cyan]AI is thinking...[/bold cyan]",
            spinner="dots"
        ):

            request = {
                "model": "gemini-3.5-flash-lite",
                "input": user_input
            }

            if previous_interaction_id:
                request["previous_interaction_id"] = previous_interaction_id

            response = client.interactions.create(**request)

        previous_interaction_id = response.id

        console.print()
        console.print(
            Panel(
                Markdown(response.output_text or "No response received."),
                title="[bold bright_cyan]AI RESPONSE[/bold bright_cyan]",
                border_style="bright_cyan",
                padding=(1, 2)
            )
        )

    except Exception as e:
        console.print(
            f"\n[bold red]ERROR:[/bold red] {e}"
        )