import customtkinter as ctk
from datetime import datetime

from database import add_transaction


def open_add_income_window(refresh_callback):

    window = ctk.CTkToplevel()

    window.title("Add Income")

    window.geometry("400x300")

    # Description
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

    # Category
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

    # Amount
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

    def add_income():

        description = description_entry.get()

        category = category_entry.get()

        amount = float(
            amount_entry.get()
        )

        add_transaction(
            datetime.now().strftime("%Y-%m-%d"),
            "Income",
            category,
            description,
            amount
        )

        refresh_callback()

        window.destroy()

    add_button = ctk.CTkButton(
        window,
        text="Add Income",
        command=add_income
    )

    add_button.pack(
        pady=20
    )