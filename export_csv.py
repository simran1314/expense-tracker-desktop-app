import sqlite3
import pandas as pd


def export_csv():

    conn = sqlite3.connect("expenses.db")

    df = pd.read_sql_query(
        "SELECT * FROM transactions",
        conn
    )

    conn.close()

    df.to_csv(
        "transactions.csv",
        index=False
    )

    print("CSV exported successfully.")