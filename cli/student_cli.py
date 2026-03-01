from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from services.student import (
    create_student,
    list_students,
    get_student,
)

console = Console()


def student_menu():
    while True:
        console.clear()

        console.print("[bold green]Student Menu[/bold green]")
        console.print("1. Add Student")
        console.print("2. List Students")
        console.print("3. View Student")
        console.print("4. Back")

        choice = Prompt.ask("Select option")

        if choice == "1":
            add_student_ui()
        elif choice == "2":
            list_students_ui()
        elif choice == "3":
            view_student_ui()
        elif choice == "4":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")


def add_student_ui():
    name = Prompt.ask("Name")
    dept = Prompt.ask("Department")
    year = int(Prompt.ask("Year"))
    phone = Prompt.ask("Phone")

    try:
        student_id = create_student(name, dept, year, phone)
        console.print(f"[green]Student created with ID: {student_id}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")


def list_students_ui():
    students = list_students()

    table = Table(title="Students")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Dept")
    table.add_column("Year")
    table.add_column("Status")

    for s in students:
        table.add_row(
            str(s["_id"]),
            s["name"],
            s.get("dept", ""),
            str(s.get("year", "")),
            s.get("status", "")
        )

    console.print(table)
    console.input("Press Enter to continue...")


def view_student_ui():
    student_id = Prompt.ask("Enter Student ID")

    try:
        student = get_student(student_id)
        console.print(student)
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")