import sqlite3


def create_table():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            type TEXT,
            category TEXT,
            description TEXT,
            amount REAL
        )
    """)

    conn.commit()
    conn.close()


def add_transaction(date, transaction_type,
                    category, description, amount):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (date, type, category, description, amount)
        VALUES (?, ?, ?, ?, ?)
    """, (date,
          transaction_type,
          category,
          description,
          amount))

    conn.commit()
    conn.close()


def get_transactions():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")

    transactions = cursor.fetchall()

    conn.close()

    return transactions


def delete_transaction(transaction_id):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id=?",
        (transaction_id,)
    )

    conn.commit()

    conn.close()

def update_transaction(transaction_id,
                       category,
                       description,
                       amount):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        UPDATE transactions
        SET category=?,
            description=?,
            amount=?
        WHERE id=?
    """, (
        category,
        description,
        amount,
        transaction_id
    ))

    conn.commit()

    conn.close()

def search_transaction(keyword):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM transactions
        WHERE description LIKE ?
    """, ('%' + keyword + '%',))

    results = cursor.fetchall()

    conn.close()

    return results

def get_summary():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
    """)

    income = cursor.fetchone()[0]

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
    """)

    expense = cursor.fetchone()[0]

    conn.close()

    income = income or 0
    expense = expense or 0

    balance = income - expense

    return income, expense, balance

def monthly_summary(month):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Income'
        AND substr(date,1,7)=?
    """, (month,))

    income = cursor.fetchone()[0]

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
        AND substr(date,1,7)=?
    """, (month,))

    expense = cursor.fetchone()[0]

    conn.close()

    income = income or 0
    expense = expense or 0

    balance = income - expense

    return income, expense, balance

def category_analysis():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount)
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
    """)

    results = cursor.fetchall()

    conn.close()

    return results

def highest_spending_category():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT category,
               SUM(amount) as total
        FROM transactions
        WHERE type='Expense'
        GROUP BY category
        ORDER BY total DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()

    return result

def largest_expense():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT description,
               amount
        FROM transactions
        WHERE type='Expense'
        ORDER BY amount DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()

    return result

def average_daily_spending():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT AVG(daily_total)
        FROM (
            SELECT date,
                   SUM(amount) as daily_total
            FROM transactions
            WHERE type='Expense'
            GROUP BY date
        )
    """)

    result = cursor.fetchone()[0]

    conn.close()

    return result or 0

def transaction_count():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM transactions
    """)

    count = cursor.fetchone()[0]

    conn.close()

    return count

def create_users_table():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            username TEXT PRIMARY KEY,
            password BLOB
        )
    """)

    conn.commit()

    conn.close()

def get_total_expense():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM transactions
        WHERE type='Expense'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total or 0