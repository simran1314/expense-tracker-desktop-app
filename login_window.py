import customtkinter as ctk
import sqlite3
import bcrypt


def open_login_window():

    window = ctk.CTk()

    window.title("Login")

    window.geometry("400x250")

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

    def login():

        username = username_entry.get()

        password = password_entry.get()

        conn = sqlite3.connect(
            "expenses.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT password
            FROM users
            WHERE username=?
            """,
            (
                username,
            )
        )

        row = cursor.fetchone()

        conn.close()

        if row and bcrypt.checkpw(
                password.encode(),
                row[0]
        ):

            print(
                "Login successful"
            )

            window.destroy()

    login_button = ctk.CTkButton(
        window,
        text="Login",
        command=login
    )

    login_button.pack(
        pady=20
    )

    window.mainloop()