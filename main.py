from user_management import register_user, authenticate_user
from transaction_management import add_transaction, view_balance, generate_report
from budget_management import setup_category_budget
from datetime_management import days_until_end_of_month, days_until_end_of_week
from logging_management import log_transaction, log_error

def main():
    print("Вас вітає фінансовий трекер!")
    username = input("Введіть логін: ")
    password = input("Введіть пароль: ")
    if authenticate_user(username, password):
        while True:
            command = input("Введіть команду (add, balance, report, setup_budget, days_left, exit): ")
            if command == "add":
                amount = float(input("Введіть суму: "))
                date = input("Введіть дату (YYYY-MM-DD): ")
                category = input("Введіть категорію: ")
                add_transaction(username, amount, date, category)
                log_transaction(len(transactions), username, amount, date, category)
            elif command == "balance":
                view_balance(username)
            elif command == "report":
                generate_report(username)
            elif command == "setup_budget":
                category = input("Введіть категорію: ")
                budget = float(input(f"Встановіть бюджет для {category}: "))
                setup_category_budget(category, budget)
            elif command == "days_left":
                days_until_end_of_month()
                days_until_end_of_week()
            elif command == "exit":
                print("Вихід із системи.")
                break
            else:
                print("Невідома команда. Спробуйте ще раз.")

if __name__ == "__main__":
    register_user("goiteens", "Ukraine1991")
    main()