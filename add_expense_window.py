import customtkinter as ctk
from datetime import datetime

from database import add_transaction


def open_add_expense_window(refresh_callback):

    window = ctk.CTkToplevel()

    window.title("Add Expense")

    window.geometry("400x300")

    description_label = ctk.CTkLabel(
        window,
        text="Description"
    )

    description_label.pack(pady=10)

    description_entry = ctk.CTkEntry(
        window,
        width=250
    )

    description_entry.pack()

    category_label = ctk.CTkLabel(
        window,
        text="Category"
    )

    category_label.pack(pady=10)

    category_entry = ctk.CTkEntry(
        window,
        width=250
    )

    category_entry.pack()

    amount_label = ctk.CTkLabel(
        window,
        text="Amount"
    )

    amount_label.pack(pady=10)

    amount_entry = ctk.CTkEntry(
        window,
        width=250
    )

    amount_entry.pack()

    def add_expense():

        description = description_entry.get()

        category = category_entry.get()

        amount = float(
            amount_entry.get()
        )

        add_transaction(
            datetime.now().strftime("%Y-%m-%d"),
            "Expense",
            category,
            description,
            amount
        )

        refresh_callback()

        window.destroy()

    add_button = ctk.CTkButton(
        window,
        text="Add Expense",
        command=add_expense
    )

    add_button.pack(
        pady=20
    )