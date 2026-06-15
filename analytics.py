def show_summary(transactions):

    income = sum(
        t["amount"]
        for t in transactions
        if t["type"] == "Income"
    )

    expense = sum(
        t["amount"]
        for t in transactions
        if t["type"] == "Expense"
    )

    balance = income - expense

    print("\n----- SUMMARY -----")
    print("Total Income:", income)
    print("Total Expense:", expense)
    print("Balance:", balance)


def monthly_summary(transactions):

    month = input("Enter month (YYYY-MM): ")

    income = 0
    expense = 0

    for transaction in transactions:

        if transaction["date"].startswith(month):

            if transaction["type"] == "Income":
                income += transaction["amount"]

            else:
                expense += transaction["amount"]

    print("\n----- MONTHLY SUMMARY -----")
    print("Income:", income)
    print("Expense:", expense)
    print("Balance:", income - expense)


def category_analysis(transactions):

    categories = {}

    for transaction in transactions:

        if transaction["type"] == "Expense":

            category = transaction["category"]

            categories[category] = (
                categories.get(category, 0)
                + transaction["amount"]
            )

    print("\n----- CATEGORY ANALYSIS -----")

    for category, amount in categories.items():

        print(category, ":", amount)