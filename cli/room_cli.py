from rich.prompt import Prompt
from rich.console import Console
from services.room import (
    add_room,
    get_all_rooms,
    update_room_status,
    remove_room
)

console = Console()


def add_room_cli():
    room_no = Prompt.ask("Room Number")
    floor = int(Prompt.ask("Floor"))
    room_type = Prompt.ask("Type (single/double/triple)")
    capacity = int(Prompt.ask("Capacity"))

    room_id = add_room(room_no, floor, room_type, capacity)
    console.print(f"[green]Room added with ID {room_id}[/green]")


def view_rooms_cli():
    rows = get_all_rooms()
    if not rows:
        console.print("[yellow]No rooms found[/yellow]")
        return

    for row in rows:
        console.print(row)


def update_room_status_cli():
    room_id = int(Prompt.ask("Room ID"))
    status = Prompt.ask("New Status (available/full/maintenance)")
    update_room_status(room_id, status)
    console.print("[green]Status updated[/green]")


def remove_room_cli():
    room_id = int(Prompt.ask("Room ID"))
    remove_room(room_id)
    console.print("[green]Room removed[/green]")


ROOM_MENU = {
    "Add Room": add_room_cli,
    "View Rooms": view_rooms_cli,
    "Update Room Status": update_room_status_cli,
    "Remove Room": remove_room_cli,
}