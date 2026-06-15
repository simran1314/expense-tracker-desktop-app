import customtkinter as ctk

from budget_alert import (
    check_budget_alert
)


def open_budget_window():

    window = ctk.CTkToplevel()

    window.title(
        "Budget Alert"
    )

    window.geometry(
        "400x250"
    )

    entry = ctk.CTkEntry(
        window,
        placeholder_text=
        "Monthly Budget"
    )

    entry.pack(
        pady=30
    )

    result_label = ctk.CTkLabel(
        window,
        text=""
    )

    result_label.pack(
        pady=20
    )

    def check():

        budget = float(
            entry.get()
        )

        message = (
            check_budget_alert(
                budget
            )
        )

        result_label.configure(
            text=message
        )

    button = ctk.CTkButton(
        window,
        text="Check Budget",
        command=check
    )

    button.pack(
        pady=20
    )