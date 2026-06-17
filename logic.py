import csv
from datetime import datetime
from decimal import Decimal
from dataclasses import dataclass
from collections import defaultdict

transactions = []  # Global list to store parsed transactions


@dataclass
class Transaction:
    # Represents a single financial transaction with debit/credit amounts
    date: datetime
    amount_debit: Decimal
    amount_credit: Decimal
    description: str
    category: str

    def __str__(self):
        flow = (
            f"-${self.amount_debit}"
            if self.amount_debit > 0
            else f"+${self.amount_credit}"
        )
        return f"[{self.date:%Y-%m-%d}] {flow:<9} | {self.category:<12} | {self.description}"


def clean_decimal(value):
    # Remove currency symbols and thousands separators, then convert to Decimal
    cleaned = value.replace("$", "").replace(",", "").strip()
    return Decimal(cleaned or "0")


def clean_string(value):
    # Decode HTML entities and trim whitespace
    return value.replace("&amp;", "&").strip()


def sort_transactions(row):
    # Parse a CSV row into a Transaction object and add to global list
    tx = Transaction(
        date=datetime.strptime(row["Post Date"], "%m/%d/%Y"),
        amount_debit=clean_decimal(row["Debit"]),
        amount_credit=clean_decimal(row["Credit"]),
        description=row["Description"],
        category=clean_string(row["Classification"]),
    )
    transactions.append(tx)


def sort_by_category(transactions):
    # Sort and display all transactions grouped by category
    transactions.sort(key=lambda tx: tx.category)
    print(
        f"{'Date':<12} | {'Debit':>10} | {'Credit':>10} | {'Category':<15} | {'Description'}"
    )
    print("-" * 70)
    for tx in transactions:
        debit = f"${tx.amount_debit:.2f}" if tx.amount_debit else "-"
        credit = f"${tx.amount_credit:.2f}" if tx.amount_credit else "-"

        date_str = tx.date.strftime("%Y-%m-%d")
        print(
            f"{date_str:<12} | {debit:>10} | {credit:>10} | {tx.category:<15} | {tx.description}"
        )


def calculate_category_total(transactions):
    # Sum all debit amounts (spending) by category and display results
    print("\nHere is a breakdown of total spending per category: \n")
    category_totals = defaultdict(Decimal)

    for transaction in transactions:
        lower_category = transaction.category.lower()
        category_totals[lower_category] += transaction.amount_debit

    for category, total in category_totals.items():
        print(f"{category.capitalize()}: ${total:.2f}")
    return category_totals


def calc_spend_earned(transactions):
    print("\nSpent vs. Earned\n")
    spent_total = Decimal(0)
    earned_total = Decimal(0)

    for transaction in transactions:
        if transaction.amount_debit > 0:
            spent_total += transaction.amount_debit
        else:
            earned_total += transaction.amount_credit

    print(f"Earned total = ${earned_total}\n")
    print(f"Spent total = ${spent_total}\n")
    print(f"Net earned = ${earned_total - spent_total}\n")


def main():
    # Main entry point: prompt user, load CSV, and execute selected report
    print("\nWelcome to your finance tracker!")
    print(
        "\nWhat would you like to do?\n1. Print all transactions sorted by category\n2. Calculate totals per category\n3. Calculate total earned and spent"
    )

    selection = input("Type number selection: ")
    with open(
        "data/AccountHistory.csv", mode="r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)

        for row in reader:
            sort_transactions(row)

    if selection == "1":
        sort_by_category(transactions)
    elif selection == "2":
        calculate_category_total(transactions)
    elif selection == "3":
        calc_spend_earned(transactions)


if __name__ == "__main__":
    main()
