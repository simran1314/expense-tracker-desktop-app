from database import get_total_expense


def check_budget_alert(monthly_budget):

    total_expense = get_total_expense()

    percentage = (
        total_expense /
        monthly_budget
    ) * 100

    if percentage >= 100:

        return (
            f"🚨 Budget exceeded by ₹"
            f"{round(total_expense-monthly_budget,2)}"
        )

    elif percentage >= 80:

        return (
            "⚠ Warning: "
            "80% of budget used!"
        )

    else:

        return (
            "✅ Budget status healthy."
        )