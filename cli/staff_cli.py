from rich.prompt import Prompt
from rich.console import Console
from services.staff import add_staff, get_all_staff, remove_staff

console = Console()


def add_staff_cli():
    name = Prompt.ask("Name")
    role = Prompt.ask("Role (admin/warden)")
    email = Prompt.ask("Email")

    staff_id = add_staff(name, role, email)
    console.print(f"[green]Added with ID {staff_id}[/green]")


def view_staff_cli():
    rows = get_all_staff()
    for row in rows:
        console.print(row)


def remove_staff_cli():
    staff_id = int(Prompt.ask("Enter Staff ID"))
    remove_staff(staff_id)
    console.print("[green]Removed[/green]")


STAFF_MENU = {
    "Add Staff": add_staff_cli,
    "View Staff": view_staff_cli,
    "Remove Staff": remove_staff_cli,
}