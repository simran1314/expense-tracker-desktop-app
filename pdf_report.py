from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.platypus import Table

from reportlab.lib.styles import getSampleStyleSheet

from database import (
    get_summary,
    highest_spending_category,
    largest_expense,
    average_daily_spending,
    transaction_count
)


def generate_pdf():

    doc = SimpleDocTemplate(
        "monthly_report.pdf"
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "Expense Tracker Report",
        styles["Title"]
    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    income, expense, balance = get_summary()

    category = highest_spending_category()

    largest = largest_expense()

    average = average_daily_spending()

    count = transaction_count()

    data = [

        ["Total Income", income],

        ["Total Expense", expense],

        ["Balance", balance],

        ["Highest Spending Category",
         category[0] if category else "N/A"],

        ["Largest Expense",
         largest[0] if largest else "N/A"],

        ["Average Daily Spending",
         round(average, 2)],

        ["Transaction Count",
         count]

    ]

    table = Table(data)

    elements.append(table)

    doc.build(elements)

    print(
        "PDF report generated successfully."
    )