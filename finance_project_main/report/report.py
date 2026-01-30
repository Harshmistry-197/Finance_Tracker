import logging

def generate_report(users):
    user_id = input("Enter user id: ")

    if user_id not in users:
        print("User not found")
        return

    income = 0
    expense = 0
    category_expense =  {}
    for t in users[user_id]["transactions"]:
        if t["type"] == "income":
            income += t["amount"]
        else:
            expense += t["amount"]
            category_expense[t["category"]] = category_expense.get(t["category"], 0) + t["amount"]

    print("\n--- Financial Report ---")
    print("Total Income:", income)
    print("Total Expense:", expense)
    print("Savings:", income - expense)


    print("\nCategory-wise Expense:")
    for cat,amt in category_expense.items():
        budget = users[user_id]["budgets"].get(cat)
        if budget and amt > budget:
            print(cat, ":", amt, "(budgets Exceeded)")
        else:
            print(cat, ":", amt)

    logging.info(f"Report generated for {user_id}")