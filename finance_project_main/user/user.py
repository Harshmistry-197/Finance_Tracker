import logging
from finance_project_main.storage import save_data

def add_user(users):
    user_id = input("Enter user id: ")
    name = input("Enter name: ")

    if user_id in users:
        logging.warning("User already exists")
        print("User already exists")
        return

    users[user_id] = {
        "name": name,
        "transactions": [],
        "budgets": {}
    }

    save_data(users)
    logging.info(f"User added: {user_id}")
    print("User added successfully")

def view_users(users):
    if not users:
        print("No users found")
        return

    for uid, data in users.items():
        print(uid, "-", data["name"])