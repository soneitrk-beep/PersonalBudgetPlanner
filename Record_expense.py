import calendar
import json
import os
from datetime import date

from set_budget import get_amount, money

EXPENSE_FILE = "expenses.json"

def load_expenses():
    today = date.today()

    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "r") as file:
            data = json.load(file)

        if data["year"] == today.year and data["month"] == today.month:
            return data

    return {
        "year": today.year,
        "month": today.month,
        "records": []
    }


def save_expenses(data):
    with open(EXPENSE_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_day(max_day):
    while True:
        day = input(f"Enter day (1-{max_day}), or blank to go back: ")

        if day == "":
            return None

        if day.isdigit():
            day = int(day)

            if day >= 1 and day <= max_day:
                return day

        print("Invalid day. Please try again.")


def pick_category(budgets):
    while True:
        print("\nYour categories:")

        names = list(budgets.keys())

        for i in range(len(names)):
            print(i + 1, ".", names[i])

        choice = input("Choose a category number, or blank to go back: ")

        if choice == "":
            return None

        if choice.isdigit():
            choice = int(choice)

            if choice >= 1 and choice <= len(names):
                return names[choice - 1]

        print("Invalid choice. Please try again.")


def add_expense(budgets, data):

    max_day = calendar.monthrange(data["year"], data["month"])[1]

    day = get_day(max_day)

    if day is None:
        return

    category = pick_category(budgets)

    if category is None:
        return

    currency = budgets[category]["currency"]

    amount = get_amount("Enter amount spent: ")

    if amount is None:
        return

    note = input("Enter a note (optional): ")

    expense = {
        "day": day,
        "category": category,
        "amount": amount,
        "currency": currency,
        "note": note
    }

    data["records"].append(expense)

    save_expenses(data)

    print("Expense saved successfully!")


def view_records(data):
    if len(data["records"]) == 0:
        print("No expenses recorded yet.")
        return

    print(f"\nExpenses for {calendar.month_name[data['month']]} {data['year']}:")
    days = sorted({r["day"] for r in data["records"]})
    for day in days:
        print(f"Day {day}")
        for r in data["records"]:
            if r["day"] == day:
                note = f" - {r['note']}" if r["note"] else ""
                print(f"   {r['category']}: {money(r['amount'], r['currency'])}{note}")

def delete_expense(data):

    if len(data["records"]) == 0:
        print("No expenses to delete.")
        return

    print("\n========== Your Expenses ==========")

    number = 1

    for record in data["records"]:
        print(number, ".", end=" ")
        print("Day", record["day"], "-", record["category"],
              "-", money(record["amount"], record["currency"]))

        number += 1

    choice = input("\nWhich expense do you want to delete? (blank to go back): ")

    if choice == "":
        return

    if choice.isdigit():
        choice = int(choice)

        if choice >= 1 and choice <= len(data["records"]):

            deleted = data["records"].pop(choice - 1)

            save_expenses(data)

            print("\nExpense deleted successfully!")
            print("Deleted:", deleted["category"])

        else:
            print("Invalid expense number.")

    else:
        print("Please enter a valid number.")

