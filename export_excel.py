import sqlite3
import pandas as pd


def export_excel():

    conn = sqlite3.connect("expenses.db")

    df = pd.read_sql_query(
        "SELECT * FROM transactions",
        conn
    )

    conn.close()

    df.to_excel(
        "transactions.xlsx",
        index=False
    )

    print("Excel exported successfully.")