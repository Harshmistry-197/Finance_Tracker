import logging
from datetime import datetime
from finance_project_main import save_data

def add_transaction(users):
    user_id = input("Enter user id: ")

    if user_id not in users:
        logging.error("User not found")
        print("User not found")
        return

    t_type = input("Type (income/expense): ").lower()

    if t_type not in ["income", "expense"]:
        print("Invalid transaction type")
        return

    yes = 1
    while yes:
        try:
            amount = float(input("Amount: "))
            yes = 0

        except ValueError:
            logging.error("Invalid amount entered", exc_info=True)
            print("Amount must be a number\n")

    category = input("Category: ")
    total_income = 0
    total_expense = 0

    for t in users[user_id]["transactions"]:
        if t["type"] == "income":
            total_income += t["amount"]
        else:
            total_expense += t["amount"]

    if t_type == "expense" and total_income == 0:
        print("Cannot add expense without income")
        return

    if t_type == "expense" and total_expense + amount > total_income:
        print("Expense exceeds income")
        return

    users[user_id]["transactions"].append({
        "type": t_type,
        "amount": amount,
        "category": category,
        "date": str(datetime.now())
    })

    save_data(users)
    logging.info(f"{t_type} added for {user_id}")
    print("Transaction added successfully")


