import csv
import os

CSV_FILE = "transactions.csv"
REPORT_FILE = "report.txt"


def load_transactions(path):
    """Read transactions from a CSV file, skipping malformed rows."""
    transactions = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                row["amount"] = float(row["amount"])
            except (TypeError, ValueError):
                print(f"Skipping malformed row: {row}")
                continue
            transactions.append(row)
    return transactions


def build_report(transactions):
    """Build the financial report as a list of lines."""
    total_income = 0.0
    total_expenses = 0.0
    category_totals = {}

    for item in transactions:
        category = item["category"].strip().lower()
        if category == "income":
            total_income += item["amount"]
        else:
            total_expenses += item["amount"]
            category_totals[category] = category_totals.get(category, 0.0) + item["amount"]

    savings = total_income - total_expenses

    lines = [
        "FINANCIAL REPORT",
        "=" * 30,
        "",
        f"Total Income:    {total_income:,.2f}",
        f"Total Expenses:  {total_expenses:,.2f}",
        f"Net Savings:     {savings:,.2f}",
        "",
        "EXPENSES BY CATEGORY",
    ]

    for cat, total in category_totals.items():
        share = (total / total_expenses * 100) if total_expenses else 0.0
        lines.append(f"  {cat}: {total:,.2f} ({share:.1f}%)")

    if category_totals:
        biggest = max(category_totals, key=category_totals.get)
        lines.append("")
        lines.append(f"Biggest category: {biggest} ({category_totals[biggest]:,.2f})")

    return lines


def main():
    if not os.path.exists(CSV_FILE):
        raise SystemExit(f"Input file not found: {CSV_FILE}")

    transactions = load_transactions(CSV_FILE)
    if not transactions:
        raise SystemExit("No valid transactions found - nothing to report.")

    lines = build_report(transactions)
    report = "\n".join(lines)

    print(report)

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report + "\n")

    print(f"\nReport saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()
