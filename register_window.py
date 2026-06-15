import customtkinter as ctk
import bcrypt
import sqlite3


def open_register_window():

    window = ctk.CTkToplevel()

    window.title("Register")

    window.geometry("400x300")

    username_entry = ctk.CTkEntry(
        window,
        placeholder_text="Username"
    )

    username_entry.pack(
        pady=15
    )

    password_entry = ctk.CTkEntry(
        window,
        placeholder_text="Password",
        show="*"
    )

    password_entry.pack(
        pady=15
    )

    confirm_entry = ctk.CTkEntry(
        window,
        placeholder_text="Confirm Password",
        show="*"
    )

    confirm_entry.pack(
        pady=15
    )

    def register():

        username = username_entry.get()

        password = password_entry.get()

        confirm = confirm_entry.get()

        if password != confirm:

            return

        hashed_password = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        conn = sqlite3.connect(
            "expenses.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users
            VALUES (?,?)
            """,
            (
                username,
                hashed_password
            )
        )

        conn.commit()

        conn.close()

        window.destroy()

    register_button = ctk.CTkButton(
        window,
        text="Register",
        command=register
    )

    register_button.pack(
        pady=20
    )