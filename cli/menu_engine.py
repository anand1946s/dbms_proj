from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
import os

console = Console()


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    console.print("\n[cyan]Press Enter to continue...[/cyan]")
    input()


def run_menu(title, options):
    while True:
        clear()
        console.print(Panel.fit(title))

        keys = list(options.keys())

        for i, key in enumerate(keys, 1):
            console.print(f"[{i}] {key}")

        console.print(f"[{len(keys) + 1}] Back")

        choice = Prompt.ask("\nSelect option")

        if not choice.isdigit():
            continue

        choice = int(choice)

        if 1 <= choice <= len(keys):
            try:
                options[keys[choice - 1]]()
            except Exception as e:
                console.print(f"[red]Error: {e}[/red]")
            pause()

        elif choice == len(keys) + 1:
            return