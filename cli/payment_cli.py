from rich.prompt import Prompt
from rich.console import Console
from services.payment import (
    add_payment,
    get_all_payments,
    get_payments_by_student,
    remove_payment
)

console = Console()


def add_payment_cli():
    student_id = int(Prompt.ask("Student ID"))
    amount = float(Prompt.ask("Amount"))
    fee_type = Prompt.ask("Fee Type (room/mess/other)")
    month = Prompt.ask("Month (e.g., Feb 2025)")
    receipt_no = Prompt.ask("Receipt No")

    payment_id = add_payment(student_id, amount, fee_type, month, receipt_no)
    console.print(f"[green]Payment added. ID: {payment_id}[/green]")


def view_all_payments_cli():
    rows = get_all_payments()
    for row in rows:
        console.print(row)


def view_student_payments_cli():
    student_id = int(Prompt.ask("Student ID"))
    rows = get_payments_by_student(student_id)
    for row in rows:
        console.print(row)


def remove_payment_cli():
    payment_id = int(Prompt.ask("Payment ID"))
    remove_payment(payment_id)
    console.print("[green]Payment removed[/green]")


PAYMENT_MENU = {
    "Add Payment": add_payment_cli,
    "View All Payments": view_all_payments_cli,
    "View Payments by Student": view_student_payments_cli,
    "Remove Payment": remove_payment_cli,
}