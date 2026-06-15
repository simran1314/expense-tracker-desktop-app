import customtkinter as ctk

from tkinter import messagebox

from database import (
    update_transaction,
    delete_transaction
)


def edit_selected(tree, refresh_callback):

    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0])["values"]

    transaction_id = values[0]

    window = ctk.CTkToplevel()

    window.title("Edit Transaction")

    window.geometry("400x300")

    category_entry = ctk.CTkEntry(
        window,
        width=250
    )

    category_entry.insert(
        0,
        values[3]
    )

    category_entry.pack(
        pady=10
    )

    description_entry = ctk.CTkEntry(
        window,
        width=250
    )

    description_entry.insert(
        0,
        values[4]
    )

    description_entry.pack(
        pady=10
    )

    amount_entry = ctk.CTkEntry(
        window,
        width=250
    )

    amount_entry.insert(
        0,
        values[5]
    )

    amount_entry.pack(
        pady=10
    )

    def save_changes():

        update_transaction(
            transaction_id,
            category_entry.get(),
            description_entry.get(),
            float(amount_entry.get())
        )

        refresh_callback()

        window.destroy()

    save_button = ctk.CTkButton(
        window,
        text="Save Changes",
        command=save_changes
    )

    save_button.pack(
        pady=20
    )


def delete_selected(tree, refresh_callback):

    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0])["values"]

    transaction_id = values[0]

    answer = messagebox.askyesno(
    "Confirm Delete",
    "Are you sure you want to delete this transaction?"
    )

    if answer:

        delete_transaction(
        transaction_id
    )

    refresh_callback()