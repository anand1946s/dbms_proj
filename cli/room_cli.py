# cli/room_cli.py

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

from services.room import (
    create_room,
    list_rooms,
    get_room,
    update_room,
    delete_room
)

console = Console()


def room_menu():
    while True:
        console.clear()

        console.print("[bold green]Room Menu[/bold green]")
        console.print("1. Add Room")
        console.print("2. List Rooms")
        console.print("3. View Room")
        console.print("4. Update Room")
        console.print("5. Delete Room")
        console.print("6. Back")

        choice = Prompt.ask("Select option")

        if choice == "1":
            add_room_ui()
        elif choice == "2":
            list_rooms_ui()
        elif choice == "3":
            view_room_ui()
        elif choice == "4":
            update_room_ui()
        elif choice == "5":
            delete_room_ui()
        elif choice == "6":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")


def add_room_ui():
    room_no = Prompt.ask("Room Number")
    floor = int(Prompt.ask("Floor"))
    room_type = Prompt.ask("Type (single/double/triple)")
    capacity = int(Prompt.ask("Capacity"))

    try:
        room_id = create_room(room_no, floor, room_type, capacity)
        console.print(f"[green]Room created with ID: {room_id}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def list_rooms_ui():
    rooms = list_rooms()

    table = Table(title="Rooms")
    table.add_column("ID")
    table.add_column("Room No")
    table.add_column("Floor")
    table.add_column("Type")
    table.add_column("Capacity")
    table.add_column("Status")

    for r in rooms:
        table.add_row(
            str(r["_id"]),
            r["room_no"],
            str(r["floor"]),
            r["type"],
            str(r["capacity"]),
            r.get("status", "")
        )

    console.print(table)
    console.input("Press Enter to continue...")

def view_room_ui():
    room_id = Prompt.ask("Enter Room ID")

    try:
        room = get_room(room_id)
        console.print(room)
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def update_room_ui():
    room_id = Prompt.ask("Enter Room ID")

    field = Prompt.ask("Field to update (room_no/floor/type/capacity/status)")
    value = Prompt.ask("New value")

    # convert numeric fields
    if field in ["floor", "capacity"]:
        value = int(value)

    try:
        update_room(room_id, {field: value})
        console.print("[green]Room updated successfully[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def delete_room_ui():
    room_id = Prompt.ask("Enter Room ID")

    try:
        delete_room(room_id)
        console.print("[green]Room deleted successfully[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")