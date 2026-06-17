"""Tests for the category totaling logic."""
from logic import calculate_category_total
from collections import namedtuple
from decimal import Decimal

Transaction = namedtuple("Transaction", ["category", "amount_debit"])


def test_calculate_category_totals_sums_correctly():
    # Verify that multiple transactions are aggregated per category
    mock_transactions = [
        Transaction(category="Groceries", amount_debit=Decimal("45.50")),
        Transaction(category="Utilities", amount_debit=Decimal("120.00")),
        Transaction(category="Groceries", amount_debit=Decimal("15.25")),
    ]

    result = calculate_category_total(mock_transactions)

    assert result["groceries"] == Decimal("60.75")
    assert result["utilities"] == Decimal("120.00")
    assert len(result) == 2


def test_calculate_category_totals_single_transaction():
    # Verify behavior with just one transaction
    mock_transactions = [
        Transaction(category="Groceries", amount_debit=Decimal("45.50")),
    ]

    result = calculate_category_total(mock_transactions)

    assert len(result) == 1
    assert result["groceries"] == Decimal("45.50")


def test_calculate_category_totals_capitalization():
    # Verify that category names are normalized to lowercase for grouping
    mock_transactions = [
        Transaction(category="Groceries", amount_debit=Decimal("45.50")),
        Transaction(category="GROCERIES", amount_debit=Decimal("45.50")),
    ]

    result = calculate_category_total(mock_transactions)

    assert len(result) == 1
