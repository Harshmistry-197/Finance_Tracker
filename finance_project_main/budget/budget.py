import logging
from finance_project_main.storage import save_data

def set_budget(users):
    user_id = input("Enter user id: ")

    if user_id not in users:
        print("User not found")
        return

    yes = 1
    category = input("Category: ")

    while yes:
        try:
            limit = float(input("budgets limit: "))
            yes = 0
        except ValueError as v:
            logging.error("Invalid budgets value", exc_info=True)
            print("Budget Limit must be a number")


    users[user_id]["budgets"][category] = limit
    save_data(users)

    logging.info(f"budgets set for {user_id} - {category}")
    print("budgets set successfully")