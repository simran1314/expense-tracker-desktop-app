from tkinter import ttk
from database import get_transactions


def create_transaction_table(parent):

    # Create scrollbar
    scrollbar = ttk.Scrollbar(
        parent,
        orient="vertical"
    )

    # Create table
    tree = ttk.Treeview(
        parent,
        columns=(
            "ID",
            "Date",
            "Type",
            "Category",
            "Description",
            "Amount"
        ),
        show="headings",
        height=10
    )

    # Headings
    tree.heading("ID", text="ID")
    tree.heading("Date", text="Date")
    tree.heading("Type", text="Type")
    tree.heading("Category", text="Category")
    tree.heading("Description", text="Description")
    tree.heading("Amount", text="Amount")

    # Column widths
    tree.column("ID", width=50)
    tree.column("Date", width=100)
    tree.column("Type", width=100)
    tree.column("Category", width=120)
    tree.column("Description", width=180)
    tree.column("Amount", width=100)

    # Connect scrollbar
    tree.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.config(
        command=tree.yview
    )

    # Pack widgets
    tree.pack(
        side="left",
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    refresh_table(tree)

    return tree


def refresh_table(tree):

    # Clear old rows
    for item in tree.get_children():
        tree.delete(item)

    # Insert rows
    transactions = get_transactions()

    for transaction in transactions:

        tree.insert(
            "",
            "end",
            values=transaction
        )