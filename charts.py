import sqlite3
import matplotlib.pyplot as plt


def pie_chart():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """)

    data = cursor.fetchall()

    conn.close()

    if len(data) == 0:

        print("No expenses found.")

        return

    categories = [row[0] for row in data]

    amounts = [row[1] for row in data]

    plt.figure(figsize=(6, 6))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution")

    plt.show()


def bar_chart():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """)

    data = cursor.fetchall()

    conn.close()

    if len(data) == 0:

        print("No expenses found.")

        return

    categories = [row[0] for row in data]

    amounts = [row[1] for row in data]

    plt.figure(figsize=(8, 5))

    plt.bar(
        categories,
        amounts
    )

    plt.xlabel("Category")

    plt.ylabel("Amount")

    plt.title("Expenses by Category")

    plt.show()