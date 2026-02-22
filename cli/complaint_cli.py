from rich.prompt import Prompt
from rich.console import Console
from services.complaints import (
    add_complaint,
    get_all_complaints,
    get_open_complaints,
    update_complaint_status,
    remove_complaint
)

console = Console()


def add_complaint_cli():
    student_id = int(Prompt.ask("Student ID"))
    description = Prompt.ask("Description")

    complaint_id = add_complaint(student_id, description)
    console.print(f"[green]Complaint added. ID: {complaint_id}[/green]")


def view_all_complaints_cli():
    rows = get_all_complaints()
    for row in rows:
        console.print(row)


def view_open_complaints_cli():
    rows = get_open_complaints()
    for row in rows:
        console.print(row)


def update_complaint_status_cli():
    complaint_id = int(Prompt.ask("Complaint ID"))
    status = Prompt.ask("New Status (open/in_progress/resolved)")
    update_complaint_status(complaint_id, status)
    console.print("[green]Status updated[/green]")


def remove_complaint_cli():
    complaint_id = int(Prompt.ask("Complaint ID"))
    remove_complaint(complaint_id)
    console.print("[green]Complaint removed[/green]")


COMPLAINT_MENU = {
    "Add Complaint": add_complaint_cli,
    "View All Complaints": view_all_complaints_cli,
    "View Open Complaints": view_open_complaints_cli,
    "Update Complaint Status": update_complaint_status_cli,
    "Remove Complaint": remove_complaint_cli,
}