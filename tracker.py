import csv

income = []
expenses = []

with open("transactions.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        amount = int(row["amount"])
        row["amount"] = amount

        if row["category"] == "income":
            income.append(row)
        else:
            expenses.append(row)

total_income = 0
for item in income:
    total_income += item["amount"]

total_expenses = 0
for item in expenses:
    total_expenses += item["amount"]

savings = total_income - total_expenses

category_totals = {}

for item in expenses:
    cat = item["category"]
    if cat not in category_totals:
        category_totals[cat] = 0
    category_totals[cat] += item["amount"]

print(f"Total Income:    {total_income}")
print(f"Total Expenses:  {total_expenses}")
print(f"Net Savings:     {savings}")
print()

print("=== EXPENSES BY CATEGORY ===")
for cat, total in category_totals.items():
    print(f"  {cat}: {total}")

most_expensive = max(category_totals, key=category_totals.get)

print()
print(f"Biggest expense category: {most_expensive} ({category_totals[most_expensive]})")

print()
print("=== EXPENSE BREAKDOWN (%) ===")
for cat, total in category_totals.items():
    percent = (total / total_expenses) * 100
    print(f"  {cat}: {percent:.1f}%")


with open("report.txt", "w") as f:
    f.write("FINANCIAL REPORT\n")
    f.write("=" * 30 + "\n\n")
    f.write(f"Total Income:    {total_income}\n")
    f.write(f"Total Expenses:  {total_expenses}\n")
    f.write(f"Net Savings:     {savings}\n\n")

    f.write("EXPENSES BY CATEGORY\n")
    for cat, total in category_totals.items():
        percent = (total / total_expenses) * 100
        f.write(f"  {cat}: {total} ({percent:.1f}%)\n")

    f.write(f"\nBiggest category: {most_expensive}\n")

print("\nReport saved to report.txt")