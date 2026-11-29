from datetime import date

from set_budget import money


def spent_this_month(data, category):

    total = 0
    for record in data["records"]:
        if record["category"] == category:
            total = total + record["amount"]
    return total


def spent_today(data, category, today):
    
    total = 0
    for record in data["records"]:
        if record["category"] == category and record["day"] == today:
            total = total + record["amount"]
    return total


def show_line(label, limit, spent, currency):
    
    if limit is None:
        return  

    left = limit - spent
    if left >= 0:
        print(f"  {label}: spent {money(spent, currency)} of {money(limit, currency)}"
              f" -> {money(left, currency)} left")
    else:
        print(f"  {label}: spent {money(spent, currency)} of {money(limit, currency)}"
              f" -> OVER by {money(-left, currency)}")


def show_remaining_balance(budgets, data):
    if len(budgets) == 0:
        print("Please set a budget first (option 1).")
        return

    today = date.today().day

    print("\n===== Remaining Balance =====")
    for category in budgets:
        limits = budgets[category]
        currency = limits["currency"]

        month_total = spent_this_month(data, category)
        today_total = spent_today(data, category, today)

        print(f"\n{category}")
        show_line("This month", limits["monthly"], month_total, currency)
        show_line("Today", limits["daily"], today_total, currency)

