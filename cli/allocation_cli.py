# cli/allocation_cli.py

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from bson import ObjectId

from services.student import list_students
from services.room import list_rooms
from services.staff import list_staff

from services.allocation import (
    allocate_room,
    vacate_room,
    list_active_allocations,
    get_student_allocation
)

from db.connection import db

console = Console()

def allocation_menu():
    while True:
        console.clear()

        console.print("[bold green]Allocation Menu[/bold green]")
        console.print("1. Allocate Room")
        console.print("2. Vacate Room")
        console.print("3. List Active Allocations")
        console.print("4. View Student Allocation")
        console.print("5. Back")

        choice = Prompt.ask("Select option")

        if choice == "1":
            allocate_room_ui()
        elif choice == "2":
            vacate_room_ui()
        elif choice == "3":
            list_allocations_ui()
        elif choice == "4":
            view_student_allocation_ui()
        elif choice == "5":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")

def allocate_room_ui():
    student_id = select_student()
    if not student_id:
        console.input("Press Enter to continue...")
        return

    room_id = select_room()
    if not room_id:
        console.input("Press Enter to continue...")
        return

    staff_id = select_staff()
    if not staff_id:
        console.input("Press Enter to continue...")
        return

    try:
        msg = allocate_room(student_id, room_id, staff_id)
        console.print(f"[green]{msg}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")


def vacate_room_ui():
    student_id = select_student()
    if not student_id:
        console.input("Press Enter to continue...")
        return

    try:
        msg = vacate_room(student_id)
        console.print(f"[green]{msg}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def list_allocations_ui():
    allocations = list_active_allocations()

    table = Table(title="Active Allocations")
    table.add_column("Allocation ID")
    table.add_column("Student Name")
    table.add_column("Room No")
    table.add_column("Allocated Date")

    for a in allocations:
        student = db.students.find_one({"_id": a["student_id"]})
        room = db.rooms.find_one({"_id": a["room_id"]})

        student_name = student["name"] if student else "Unknown"
        room_no = room["room_no"] if room else "Unknown"

        table.add_row(
            str(a["_id"]),
            student_name,
            room_no,
            str(a["allocated_date"].date())
        )

    console.print(table)
    console.input("Press Enter to continue...")

def view_student_allocation_ui():
    student_id = Prompt.ask("Enter Student ID")

    try:
        allocation = get_student_allocation(student_id)

        if not allocation:
            console.print("[yellow]No active allocation[/yellow]")
        else:
            student = db.students.find_one({"_id": allocation["student_id"]})
            room = db.rooms.find_one({"_id": allocation["room_id"]})

            console.print(f"[bold]Student:[/bold] {student['name']}")
            console.print(f"[bold]Room:[/bold] {room['room_no']}")
            console.print(f"[bold]Allocated On:[/bold] {allocation['allocated_date']}")

    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def select_student():
    students = list_students()

    if not students:
        console.print("[red]No students found[/red]")
        return None

    console.print("\n[bold]Select Student:[/bold]")
    for i, s in enumerate(students, start=1):
        console.print(f"{i}. {s['name']} ({s.get('dept','')})")

    choice = int(Prompt.ask("Enter number"))

    if choice < 1 or choice > len(students):
        console.print("[red]Invalid selection[/red]")
        return None

    return str(students[choice - 1]["_id"])

def select_room():
    rooms = list_rooms()

    if not rooms:
        console.print("[red]No rooms found[/red]")
        return None

    console.print("\n[bold]Select Room:[/bold]")
    for i, r in enumerate(rooms, start=1):
        console.print(
            f"{i}. {r['room_no']} "
            f"(Floor {r['floor']}, {r['type']}, Status: {r['status']})"
        )

    choice = int(Prompt.ask("Enter number"))

    if choice < 1 or choice > len(rooms):
        console.print("[red]Invalid selection[/red]")
        return None

    return str(rooms[choice - 1]["_id"])

def select_staff():
    staff = list_staff()

    if not staff:
        console.print("[red]No staff found[/red]")
        return None

    console.print("\n[bold]Select Staff:[/bold]")
    for i, s in enumerate(staff, start=1):
        console.print(f"{i}. {s['name']} ({s['role']})")

    choice = int(Prompt.ask("Enter number"))

    if choice < 1 or choice > len(staff):
        console.print("[red]Invalid selection[/red]")
        return None

    return str(staff[choice - 1]["_id"])