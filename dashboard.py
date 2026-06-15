import customtkinter as ctk

from database import (
    get_summary,
    transaction_count
)


def create_dashboard(parent):

    income, expense, balance = get_summary()

    count = transaction_count()

    cards_frame = ctk.CTkFrame(parent)

    cards_frame.pack(
    pady=20
    )

    cards_frame.grid_columnconfigure(0, weight=1)
    cards_frame.grid_columnconfigure(1, weight=1)
    cards_frame.grid_columnconfigure(2, weight=1)
    cards_frame.grid_columnconfigure(3, weight=1)

    # Income Card
    income_card = ctk.CTkFrame(
        cards_frame,
        width=180,
        height=100
    )

    income_card.grid(
        row=0,
        column=0,
        padx=25
    )

    income_label = ctk.CTkLabel(
        income_card,
        text=f"Income\n₹{income}",
        font=("Arial", 20)
    )

    income_label.pack(
        pady=25
    )

    # Expense Card
    expense_card = ctk.CTkFrame(
        cards_frame,
        width=180,
        height=100
    )

    expense_card.grid(
        row=0,
        column=1,
        padx=25
    )

    expense_label = ctk.CTkLabel(
        expense_card,
        text=f"Expense\n₹{expense}",
        font=("Arial", 20)
    )

    expense_label.pack(
        pady=25
    )

    # Balance Card
    balance_card = ctk.CTkFrame(
        cards_frame,
        width=180,
        height=100
    )

    balance_card.grid(
        row=0,
        column=2,
        padx=25
    )

    balance_label = ctk.CTkLabel(
        balance_card,
        text=f"Balance\n₹{balance}",
        font=("Arial", 20)
    )

    balance_label.pack(
        pady=25
    )

    # Transactions Card
    count_card = ctk.CTkFrame(
        cards_frame,
        width=180,
        height=100
    )

    count_card.grid(
        row=0,
        column=3,
        padx=25
    )

    count_label = ctk.CTkLabel(
        count_card,
        text=f"Transactions\n{count}",
        font=("Arial", 20)
    )

    count_label.pack(
        pady=25
    )

    return (
        income_label,
        expense_label,
        balance_label,
        count_label
    )


def update_dashboard(
        income_label,
        expense_label,
        balance_label,
        count_label):

    income, expense, balance = get_summary()

    count = transaction_count()

    income_label.configure(
        text=f"Income\n₹{income}"
    )

    expense_label.configure(
        text=f"Expense\n₹{expense}"
    )

    balance_label.configure(
        text=f"Balance\n₹{balance}"
    )

    count_label.configure(
        text=f"Transactions\n{count}"
    )