from rich.prompt import Prompt
from rich.console import Console
from services.allocation import (
    allocate_room,
    vacate_room,
    get_current_allocations
)

console = Console()


def allocate_room_cli():
    student_id = int(Prompt.ask("Student ID"))
    room_id = int(Prompt.ask("Room ID"))
    staff_id = int(Prompt.ask("Allocated By (Staff ID)"))

    allocation_id = allocate_room(student_id, room_id, staff_id)
    console.print(f"[green]Allocated successfully. ID: {allocation_id}[/green]")


def vacate_room_cli():
    student_id = int(Prompt.ask("Student ID"))
    vacate_room(student_id)
    console.print("[green]Room vacated[/green]")


def view_allocations_cli():
    rows = get_current_allocations()
    if not rows:
        console.print("[yellow]No active allocations[/yellow]")
        return

    for row in rows:
        console.print(row)


ALLOCATION_MENU = {
    "Allocate Room": allocate_room_cli,
    "Vacate Room": vacate_room_cli,
    "View Current Allocations": view_allocations_cli,
}