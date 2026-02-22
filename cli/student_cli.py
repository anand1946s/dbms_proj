from rich.prompt import Prompt
from rich.console import Console
from services.student import add_student, get_all_students, remove_student

console = Console()


def add_student_cli():
    name = Prompt.ask("Name")
    dept = Prompt.ask("Department")
    year = int(Prompt.ask("Year (1-4)"))
    phone = Prompt.ask("Phone")

    student_id = add_student(name, dept, year, phone)
    console.print(f"[green]Added with ID {student_id}[/green]")


def view_students_cli():
    rows = get_all_students()

    if not rows:
        console.print("[yellow]No students found[/yellow]")
        return

    for row in rows:
        console.print(row)


def remove_student_cli():
    student_id = int(Prompt.ask("Enter Student ID"))
    remove_student(student_id)
    console.print("[green]Removed[/green]")


STUDENT_MENU = {
    "Add Student": add_student_cli,
    "View Students": view_students_cli,
    "Remove Student": remove_student_cli,
}