import customtkinter as ctk


current_mode = "dark"


def toggle_mode():

    global current_mode

    if current_mode == "dark":

        current_mode = "light"

        ctk.set_appearance_mode(
            "light"
        )

    else:

        current_mode = "dark"

        ctk.set_appearance_mode(
            "dark"
        )