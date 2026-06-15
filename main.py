from datetime import datetime

from database import (
    create_table,
    add_transaction,
    get_transactions,
    delete_transaction,
    update_transaction,
    search_transaction,
    get_summary,
    monthly_summary,
    category_analysis,
    highest_spending_category,
    largest_expense,
    average_daily_spending,
    transaction_count
)

from charts import (
    pie_chart,
    bar_chart
)

from trend_chart import monthly_trend

from export_csv import export_csv

from export_excel import export_excel

from pdf_report import generate_pdf


# Create database table
create_table()

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Transactions")
    print("4. Delete Transaction")
    print("5. Edit Transaction")
    print("6. Search Transaction")
    print("7. Show Summary")
    print("8. Monthly Summary")
    print("9. Category Analysis")
    print("10. Pie Chart")
    print("11. Bar Chart")
    print("12. Export CSV")
    print("13. Export Excel")
    print("14. Advanced Insights")
    print("15. Monthly Trend Graph")
    print("16. Generate PDF Report")
    print("17. Exit")

    choice = input("Enter choice: ")

    # Add Income
    if choice == "1":

        description = input("Enter description: ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))

        add_transaction(
            datetime.now().strftime("%Y-%m-%d"),
            "Income",
            category,
            description,
            amount
        )

        print("Income added.")

    # Add Expense
    elif choice == "2":

        description = input("Enter description: ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))

        add_transaction(
            datetime.now().strftime("%Y-%m-%d"),
            "Expense",
            category,
            description,
            amount
        )

        print("Expense added.")

    # Show Transactions
    elif choice == "3":

        transactions = get_transactions()

        if len(transactions) == 0:

            print("No transactions found.")

        else:

            print()

            for transaction in transactions:

                print(
                    f"ID:{transaction[0]} | "
                    f"{transaction[1]} | "
                    f"{transaction[2]} | "
                    f"{transaction[3]} | "
                    f"{transaction[4]} | "
                    f"₹{transaction[5]}"
                )

    # Delete Transaction
    elif choice == "4":

        transaction_id = int(
            input("Enter transaction ID to delete: ")
        )

        delete_transaction(transaction_id)

        print("Transaction deleted.")

    # Edit Transaction
    elif choice == "5":

        transaction_id = int(
            input("Enter transaction ID to edit: ")
        )

        category = input(
            "Enter new category: "
        )

        description = input(
            "Enter new description: "
        )

        amount = float(
            input("Enter new amount: ")
        )

        update_transaction(
            transaction_id,
            category,
            description,
            amount
        )

        print("Transaction updated.")

    # Search Transaction
    elif choice == "6":

        keyword = input(
            "Enter keyword to search: "
        )

        results = search_transaction(
            keyword
        )

        if len(results) == 0:

            print("No matching transactions found.")

        else:

            for transaction in results:

                print(
                    f"ID:{transaction[0]} | "
                    f"{transaction[1]} | "
                    f"{transaction[2]} | "
                    f"{transaction[3]} | "
                    f"{transaction[4]} | "
                    f"₹{transaction[5]}"
                )

    # Show Summary
    elif choice == "7":

        income, expense, balance = get_summary()

        print("\n----- SUMMARY -----")

        print("Total Income :", income)
        print("Total Expense:", expense)
        print("Balance      :", balance)

    # Monthly Summary
    elif choice == "8":

        month = input(
            "Enter month (YYYY-MM): "
        )

        income, expense, balance = monthly_summary(
            month
        )

        print("\n----- MONTHLY SUMMARY -----")

        print("Income :", income)
        print("Expense:", expense)
        print("Balance:", balance)

    # Category Analysis
    elif choice == "9":

        results = category_analysis()

        print("\n----- CATEGORY ANALYSIS -----")

        for category, amount in results:

            print(
                f"{category}: ₹{amount}"
            )

    # Pie Chart
    elif choice == "10":

        pie_chart()

    # Bar Chart
    elif choice == "11":

        bar_chart()

    # Export CSV
    elif choice == "12":

        export_csv()

    # Export Excel
    elif choice == "13":

        export_excel()

    # Advanced Insights
    elif choice == "14":

        category = highest_spending_category()

        expense = largest_expense()

        average = average_daily_spending()

        count = transaction_count()

        print("\n----- ADVANCED INSIGHTS -----")

        if category:

            print(
                f"Highest Spending Category: "
                f"{category[0]} (₹{category[1]})"
            )

        if expense:

            print(
                f"Largest Expense: "
                f"{expense[0]} (₹{expense[1]})"
            )

        print(
            f"Average Daily Spending: ₹{round(average, 2)}"
        )

        print(
            f"Total Transactions: {count}"
        )

    # Monthly Trend Graph
    elif choice == "15":

        monthly_trend()

    # Generate PDF Report
    elif choice == "16":

        generate_pdf()

    # Exit
    elif choice == "17":

        print("Goodbye!")

        break

    else:

        print("Invalid choice.")