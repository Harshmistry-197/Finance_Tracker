import logging
from finance_project_main import load_data,add_user,view_users,add_transaction,set_budget,generate_report,setup_logger


setup_logger()

users = load_data()

def main():
    while True:
        print("""
1. Add User
2. View Users
3. Add Transaction
4. Set Budget
5. Generate Report
6. Exit        
        """)

        choice = input("Enter choice: ")

        if choice == "1":
            add_user(users)
        elif choice == "2":
            view_users(users)
        elif choice == "3":
            add_transaction(users)
        elif choice == "4":
            set_budget(users)
        elif choice == "5":
            generate_report(users)
        elif choice == "6":
            logging.info("Application exited")
            print("Exiting application")
            break
        else:
            print("Invalid choice")

main()