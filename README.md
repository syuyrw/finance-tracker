# Finance Tracker

A command-line tool for analyzing bank transaction data. Load your account history from a CSV file and generate reports on spending by category, earnings, and more.

## Features

- **Transaction Categorization**: View all transactions sorted and organized by category
- **Spending Analysis**: Calculate total spending per category to understand where your money goes
- **Income vs. Spending**: Compare total earned against total spent to see net financial flow
- **Data Cleaning**: Automatically handles HTML entities, currency symbols, and formatting variations

## Requirements

- Python 3.7+
- No external dependencies (uses only Python standard library)

## Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/syuyrw/finance-tracker.git
   cd finance-tracker
   ```

2. **Prepare your data**: Place your bank account history in `data/AccountHistory.csv`
   - Expected CSV format with columns: `Post Date`, `Debit`, `Credit`, `Description`, `Classification`
   - Date format: `MM/DD/YYYY`
   - Amounts can include currency symbols and thousands separators (e.g., `$1,234.56`)
   - **Note**: The `data/` directory is git-ignored to protect sensitive financial information

3. **Run the application**:
   ```bash
   python logic.py
   ```

## Usage

When you run the application, you'll be presented with three options:

1. **Print all transactions sorted by category** - Lists all transactions with date, debit, credit, category, and description in a formatted table
2. **Calculate totals per category** - Displays total spending amount for each category
3. **Calculate total earned and spent** - Shows total income, total spending, and net earnings/losses

Example:
```bash
$ python logic.py
Welcome to your finance tracker!

What would you like to do?
1. Print all transactions sorted by category
2. Calculate totals per category
3. Calculate total earned and spent

Type number selection: 2
```

## Project Structure

```
finance_tracker/
├── logic.py          # Main application logic and CLI interface
├── test.py           # Unit tests for category totaling functionality
├── data/
│   └── AccountHistory.csv  # Your bank transaction data
└── README.md         # This file
```

## Testing

Run the test suite with pytest:

```bash
pytest test.py
```

Tests verify:
- Correct aggregation of multiple transactions per category
- Proper handling of single transactions
- Case-insensitive category name matching

## Data Format

The `AccountHistory.csv` file should have the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Post Date | Transaction date | 06/15/2024 |
| Debit | Amount spent (outflow) | $45.50 |
| Credit | Amount earned (inflow) | $2,000.00 |
| Description | Transaction description | Amazon Purchase |
| Classification | Category/type | Shopping |

## Example Output

```
Here is a breakdown of total spending per category: 

Groceries: $1,234.56
Utilities: $450.00
Entertainment: $125.75
```
