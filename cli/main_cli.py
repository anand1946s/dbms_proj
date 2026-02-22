from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from .menu_engine import run_menu, clear
from .staff_cli import STAFF_MENU
from .student_cli import STUDENT_MENU
from cli.student_cli import STUDENT_MENU
from .room_cli import ROOM_MENU
from .allocation_cli import ALLOCATION_MENU
from .payment_cli import PAYMENT_MENU
from .complaint_cli import COMPLAINT_MENU

console = Console()


ENTITY_REGISTRY = {
    "Staff": STAFF_MENU,
    "Students": STUDENT_MENU,
    "Rooms": ROOM_MENU,
    "Allocations": ALLOCATION_MENU,
    "Payments": PAYMENT_MENU,
    "Complaints": COMPLAINT_MENU,
}


def home():
    while True:
        clear()
        console.print(Panel.fit("Hostel Management CLI"))

        entities = list(ENTITY_REGISTRY.keys())

        for i, name in enumerate(entities, 1):
            console.print(f"[{i}] {name}")

        console.print(f"[{len(entities) + 1}] Exit")

        choice = Prompt.ask("\nSelect entity")

        if not choice.isdigit():
            continue

        choice = int(choice)

        if 1 <= choice <= len(entities):
            entity = entities[choice - 1]
            run_menu(f"{entity} Management", ENTITY_REGISTRY[entity])

        elif choice == len(entities) + 1:
            break


if __name__ == "__main__":
    home()