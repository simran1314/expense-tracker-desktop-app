from datetime import datetime


def add_transaction(transactions, transaction_type):

    description = input("Enter description: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    transaction = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "type": transaction_type,
        "category": category,
        "description": description,
        "amount": amount
    }

    transactions.append(transaction)

    print("Transaction added successfully!")


def show_transactions(transactions):

    if len(transactions) == 0:
        print("No transactions found.")
        return

    print("\n----- TRANSACTIONS -----")

    for i, transaction in enumerate(transactions, start=1):

        print(
            f"{i}. "
            f"{transaction['date']} | "
            f"{transaction['type']} | "
            f"{transaction['category']} | "
            f"{transaction['description']} | "
            f"₹{transaction['amount']}"
        )


def delete_transaction(transactions):

    show_transactions(transactions)

    if len(transactions) == 0:
        return

    index = int(input("Enter transaction number to delete: "))

    if 1 <= index <= len(transactions):

        deleted = transactions.pop(index - 1)

        print("Deleted:", deleted["description"])

    else:
        print("Invalid transaction number.")


def edit_transaction(transactions):

    show_transactions(transactions)

    if len(transactions) == 0:
        return

    index = int(input("Enter transaction number to edit: "))

    if 1 <= index <= len(transactions):

        transaction = transactions[index - 1]

        print("Leave blank to keep old value.")

        new_description = input(
            f"Description ({transaction['description']}): "
        )

        new_category = input(
            f"Category ({transaction['category']}): "
        )

        new_amount = input(
            f"Amount ({transaction['amount']}): "
        )

        if new_description:
            transaction["description"] = new_description

        if new_category:
            transaction["category"] = new_category

        if new_amount:
            transaction["amount"] = float(new_amount)

        print("Transaction updated successfully!")

    else:
        print("Invalid transaction number.")


def search_transaction(transactions):

    keyword = input("Enter keyword to search: ").lower()

    found = False

    for transaction in transactions:

        if keyword in transaction["description"].lower():

            print(
                transaction["date"],
                transaction["type"],
                transaction["category"],
                transaction["description"],
                transaction["amount"]
            )

            found = True

    if not found:
        print("No matching transactions found.")