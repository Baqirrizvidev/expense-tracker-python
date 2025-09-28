import csv
import os
from datetime import datetime

FILE = "expenses.csv"

def init_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "category", "description", "amount"])

def add_expense():
    print("\nAdd expense")
    date_str = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()
    if not date_str:
        date = datetime.today().date()
    else:
        try:
            date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date. Using today.")
            date = datetime.today().date()

    category = input("Category (e.g., food, transport): ").strip() or "misc"
    description = input("Description: ").strip()

    while True:
        amount_str = input("Amount: ").strip()
        try:
            amount = round(float(amount_str), 2)
            if amount < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a positive number, e.g., 12.50")

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([date.isoformat(), category, description, f"{amount:.2f}"])

    print("Saved!")

def show_summary():
    print("\nSummary")
    month = input("Filter by month (YYYY-MM) or press Enter for all: ").strip()

    if not os.path.exists(FILE):
        print("No data yet.")
        return

    total = 0.0
    per_cat = {}
    count = 0

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if month:
                if not row["date"].startswith(month):
                    continue
            try:
                amt = float(row["amount"])
            except ValueError:
                continue

            total += amt
            per_cat[row["category"]] = per_cat.get(row["category"], 0.0) + amt
            count += 1

    if count == 0:
        print("No matching expenses.")
        return

    print(f"Transactions: {count}")
    print(f"Total spent: ${total:.2f}")
    print("By category:")
    for cat, amt in sorted(per_cat.items(), key=lambda x: -x[1]):
        print(f"  - {cat}: ${amt:.2f}")

def list_recent():
    print("\nRecent expenses")
    n_str = input("How many recent rows to show? [5]: ").strip() or "5"
    try:
        n = int(n_str)
    except ValueError:
        n = 5

    if not os.path.exists(FILE):
        print("No data yet.")
        return

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("No data yet.")
        return

    for r in rows[-n:]:
        try:
            amt = float(r["amount"])
        except ValueError:
            amt = 0.0
        print(f"{r['date']} | {r['category']:<10} | ${amt:>.2f} | {r['description']}")

def main():
    init_file()
    while True:
        print("\nExpense Tracker")
        print("1) Add expense")
        print("2) Summary")
        print("3) List recent")
        print("4) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_summary()
        elif choice == "3":
            list_recent()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()