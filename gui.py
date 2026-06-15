import customtkinter as ctk

from database import (
    get_summary,
    transaction_count
)

from add_income_window import open_add_income_window

from add_expense_window import open_add_expense_window

from transaction_table import (
    create_transaction_table,
    refresh_table
)

from edit_delete_window import (
    edit_selected,
    delete_selected
)

from search_window import perform_search

from pdf_report import generate_pdf

from charts import pie_chart

from trend_chart import monthly_trend

from export_csv import export_csv

from export_excel import export_excel

from dashboard import (
    create_dashboard,
    update_dashboard
)

from budget_window import (
    open_budget_window
)

from appearance import (
    toggle_mode
)

# ---------------- Appearance ----------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- Main Window ----------------
app = ctk.CTk()

app.title("Expense Tracker")

app.geometry("1200x700")

# ---------------- Sidebar ----------------
sidebar = ctk.CTkFrame(
    app,
    width=200
)

sidebar.pack(
    side="left",
    fill="y"
)

title = ctk.CTkLabel(
    sidebar,
    text="Expense Tracker",
    font=("Arial", 25)
)

title.pack(
    pady=20
)

dashboard_btn = ctk.CTkButton(
    sidebar,
    text="Dashboard"
)

dashboard_btn.pack(
    pady=10
)

add_income_btn = ctk.CTkButton(
    sidebar,
    text="Add Income",
    command=lambda:
        open_add_income_window(
            refresh_gui
        )
)

add_income_btn.pack(
    pady=10
)

add_expense_btn = ctk.CTkButton(
    sidebar,
    text="Add Expense",
    command=lambda:
        open_add_expense_window(
            refresh_gui
        )
)

add_expense_btn.pack(
    pady=10
)

report_btn = ctk.CTkButton(
    sidebar,
    text="Generate PDF",
    command=generate_pdf
)

report_btn.pack(
    pady=10
)

chart_btn = ctk.CTkButton(
    sidebar,
    text="Pie Chart",
    command=pie_chart
)

chart_btn.pack(
    pady=10
)

trend_btn = ctk.CTkButton(
    sidebar,
    text="Monthly Trend",
    command=monthly_trend
)

trend_btn.pack(
    pady=10
)

csv_btn = ctk.CTkButton(
    sidebar,
    text="Export CSV",
    command=export_csv
)

csv_btn.pack(
    pady=10
)

excel_btn = ctk.CTkButton(
    sidebar,
    text="Export Excel",
    command=export_excel
)

excel_btn.pack(
    pady=10
)

budget_btn = ctk.CTkButton(
    sidebar,
    text="Budget Alert",
    command=open_budget_window
)

budget_btn.pack(
    pady=10
)

mode_btn = ctk.CTkButton(
    sidebar,
    text="Dark / Light Mode",
    command=toggle_mode
)

mode_btn.pack(
    pady=10
)

# ---------------- Main Frame ----------------
main_frame = ctk.CTkFrame(
    app
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

# ---------------- Database Values ----------------


def refresh_gui():

    refresh_table(tree)

    update_dashboard(
        income_label,
        expense_label,
        balance_label,
        count_label
    )

income_label, expense_label, balance_label, count_label = (
    create_dashboard(
        main_frame
    )
)

# ---------------- Welcome Label ----------------
welcome_label = ctk.CTkLabel(
    main_frame,
    text="Welcome to Expense Tracker Dashboard",
    font=("Arial", 28)
)

welcome_label.pack(
    pady=20
)

# ---------------- Table Label ----------------
search_frame = ctk.CTkFrame(
    main_frame
)

search_frame.pack(
    pady=10
)

search_entry = ctk.CTkEntry(
    search_frame,
    width=300,
    placeholder_text="Search transactions..."
)

search_entry.grid(
    row=0,
    column=0,
    padx=10
)

search_button = ctk.CTkButton(
    search_frame,
    text="Search",
    command=lambda:
        perform_search(
            tree,
            search_entry.get()
        )
)

search_button.grid(
    row=0,
    column=1,
    padx=10
)

show_all_button = ctk.CTkButton(
    search_frame,
    text="Show All",
    command=refresh_gui
)

show_all_button.grid(
    row=0,
    column=2,
    padx=10
)

table_label = ctk.CTkLabel(
    main_frame,
    text="Recent Transactions",
    font=("Arial", 24)
)

table_label.pack(
    pady=20
)

# ---------------- Transaction Table ----------------
tree = create_transaction_table(
    main_frame
)

button_frame = ctk.CTkFrame(
    main_frame
)

button_frame.pack(
    pady=10
)

edit_button = ctk.CTkButton(
    button_frame,
    text="Edit Selected",
    command=lambda: edit_selected(
    tree,
    refresh_gui)
)

edit_button.grid(
    row=0,
    column=0,
    padx=10
)

delete_button = ctk.CTkButton(
    button_frame,
    text="Delete Selected",
    command=lambda: delete_selected(
    tree,
    refresh_gui
)
)

delete_button.grid(
    row=0,
    column=1,
    padx=10
)

# ---------------- Run Application ----------------
app.mainloop()