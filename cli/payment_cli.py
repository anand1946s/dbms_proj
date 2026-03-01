from db.connection import db
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from bson import ObjectId
from services.payment import (
    add_payment,
    list_all_payments,
    get_student_payments,
    delete_payment
)

console = Console()


def payment_menu():
    while True:
        console.clear()

        console.print("[bold green]Payment Menu[/bold green]")
        console.print("1. Add Payment")
        console.print("2. List All Payments")
        console.print("3. View Payments of Student")
        console.print("4. Delete Payment")
        console.print("5. Back")

        choice = Prompt.ask("Select option")

        if choice == "1":
            add_payment_ui()
        elif choice == "2":
            list_payments_ui()
        elif choice == "3":
            student_payments_ui()
        elif choice == "4":
            delete_payment_ui()
        elif choice == "5":
            break
        else:
            console.print("[red]Invalid option[/red]")
            console.input("Press Enter to continue...")

def add_payment_ui():
    student_id = Prompt.ask("Student ID")
    amount = float(Prompt.ask("Amount"))
    fee_type = Prompt.ask("Fee Type (room/mess/other)")
    month = Prompt.ask("Month (e.g. Feb 2025)")
    receipt_no = Prompt.ask("Receipt Number")

    try:
        msg = add_payment(student_id, amount, fee_type, month, receipt_no)
        console.print(f"[green]{msg}[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def list_payments_ui():
    payments = list_all_payments()

    table = Table(title="All Payments")
    table.add_column("ID")
    table.add_column("Student Name")
    table.add_column("Amount")
    table.add_column("Type")
    table.add_column("Month")
    table.add_column("Receipt")

    for p in payments:
        student = db.students.find_one({"_id": p["student_id"]})
        student_name = student["name"] if student else "Unknown"

        table.add_row(
            str(p["_id"]),
            student_name,
            str(p["amount"]),
            p["fee_type"],
            p.get("month", ""),
            p["receipt_no"]
        )

    console.print(table)
    console.input("Press Enter to continue...")

def student_payments_ui():
    student_id = Prompt.ask("Enter Student ID")

    try:
        payments = get_student_payments(student_id)

        student = db.students.find_one({"_id": ObjectId(student_id)})
        student_name = student["name"] if student else "Unknown"

        table = Table(title=f"Payments of {student_name}")
        table.add_column("ID")
        table.add_column("Amount")
        table.add_column("Type")
        table.add_column("Month")
        table.add_column("Receipt")

        for p in payments:
            table.add_row(
                str(p["_id"]),
                str(p["amount"]),
                p["fee_type"],
                p.get("month", ""),
                p["receipt_no"]
            )

        console.print(table)

    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")

def delete_payment_ui():
    payment_id = Prompt.ask("Enter Payment ID")

    try:
        delete_payment(payment_id)
        console.print("[green]Payment deleted successfully[/green]")
    except Exception as e:
        console.print(f"[red]{e}[/red]")

    console.input("Press Enter to continue...")