from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from cli.staff_cli import staff_menu
from cli.student_cli import student_menu
from cli.room_cli import room_menu
from cli.allocation_cli import allocation_menu
from cli.payment_cli import payment_menu

console = Console()


def main_menu():
    while True:
        console.clear()

        console.print(
            Panel.fit(
                "[bold cyan]Hostel Management System[/bold cyan]\n"
                "1. Staff\n"
                "2. Students\n"
                "3. Rooms\n"
                "4. Allocations\n"
                "5. Payments\n"
                "6. Exit",
                title="Main Menu"
            )
        )

        choice = Prompt.ask("Select an option")

        if choice == "1":
            staff_menu()
        elif choice == "2":
            student_menu()
        elif choice == "3":
            room_menu()
        elif choice == "4":
            allocation_menu()
        elif choice == "5":
            payment_menu()
        elif choice == "6":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")


if __name__ == "__main__":
    main_menu()