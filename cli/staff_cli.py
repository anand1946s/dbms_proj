# cli/staff_cli.py

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

from services.staff import (
    create_staff,
    list_staff,
    get_staff,
    update_staff,
    delete_staff
)

console = Console()


def staff_menu():
    while True:
        console.clear()

        console.print("[bold green]Staff Menu[/bold green]")
        console.print("1. Add Staff")
        console.print("2. List Staff")
        console.print("3. View Staff")
        console.print("4. Update Staff")
        console.print("5. Delete Staff")
        console.print("6. Back")

        choice = Prompt.ask("Select option")

        if choice == "1":
            add_staff_ui()
        elif choice == "2":
            list_staff_ui()
        elif choice == "3":
            view_staff_ui()
        elif choice == "4":
            update_staff_ui()
        elif choice == "5":
            delete_staff_ui()
        elif choice == "6":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")

def add_staff_ui():
    name = Prompt.ask("Name")
    role = Prompt.ask("Role (admin/warden)")
    email = Prompt.ask("Email")

    try:
        staff_id = create_staff(name, role, email)
        console.print(f"[green]Staff created with ID: {staff_id}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def list_staff_ui():
    staff_members = list_staff()

    table = Table(title="Staff Members")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Role")
    table.add_column("Email")

    for s in staff_members:
        table.add_row(
            str(s["_id"]),
            s["name"],
            s["role"],
            s["email"]
        )

    console.print(table)
    console.input("Press Enter to continue...")

def view_staff_ui():
    staff_id = Prompt.ask("Enter Staff ID")

    try:
        staff = get_staff(staff_id)
        console.print(staff)
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def update_staff_ui():
    staff_id = Prompt.ask("Enter Staff ID")

    field = Prompt.ask("Field to update (name/role/email)")
    value = Prompt.ask("New value")

    try:
        update_staff(staff_id, {field: value})
        console.print("[green]Staff updated successfully[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def delete_staff_ui():
    staff_id = Prompt.ask("Enter Staff ID")

    try:
        delete_staff(staff_id)
        console.print("[green]Staff deleted successfully[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")