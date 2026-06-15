import sqlite3
import matplotlib.pyplot as plt


def monthly_trend():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT substr(date,1,7),
               SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY substr(date,1,7)
        ORDER BY substr(date,1,7)
    """)

    data = cursor.fetchall()

    conn.close()

    if len(data) == 0:

        print("No expense data found.")

        return

    months = [row[0] for row in data]

    amounts = [row[1] for row in data]

    plt.figure(figsize=(8,5))

    plt.plot(
        months,
        amounts,
        marker="o"
    )

    plt.xlabel("Month")

    plt.ylabel("Expense")

    plt.title("Monthly Expense Trend")

    plt.grid()

    plt.show()