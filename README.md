# Personal Finance Tracker

A Python CLI tool that reads bank transactions from a CSV file and generates a financial report showing income, expenses, category breakdown, and net savings.

## What It Does

- Reads transactions from `transactions.csv`
- Separates income and expenses (a category of `income` is money in, everything else is an expense)
- Groups expenses by category with percentage share
- Finds the biggest spending category
- Prints the report and saves it to `report.txt`

## CSV format

The script expects a `transactions.csv` next to it with this header:

```csv
date,description,amount,category
2025-01-02,Supermarket,450000,groceries
2025-01-03,Salary,8000000,income
```

Amounts can be integers or decimals (`450000.50` works). Malformed rows are skipped with a warning instead of crashing.

## How to Run

```bash
git clone https://github.com/NimaAmirnejad/Personal-Finacne-Tracker.git
cd Personal-Finacne-Tracker
python tracker.py
```

Requires Python 3.8+ (standard library only).

`report.txt` is generated output and is gitignored — it will appear after the first run.
