import getpass

from database.connection import
from repositories.transaction_repo import TransactionRepository
from services.analytics import get_income, get_expenses, calculate_total, group_by_category, get_balance
from visualization.charts import plot_expense_by_category, plot_cashflow

def action(user_id):
    while True:
        print("\nВыберите действие:")
        print("1 — Показать все транзакции")
        print("2 — Показать доходы")
        print("3 — Показать расходы")
        print("4 — Показать баланс")
        print("5 — Построить график расходов по категориям")
        print("6 — Построить график доходов")
        print("0 — Выход")

        choice = input("Введите номер действия: ")
        repo = TransactionRepository()
        transactions = repo.get_user_transactions(user_id)

        if choice == "1":
            for t in transactions:
                print(t)
        elif choice == "2":
            income = get_income(transactions)
            print(income)
        elif choice == "3":
            expenses = get_expenses(transactions)
            print(expenses)
        elif choice == "4":
            balance = get_balance(transactions)
            print(f"Баланс: {balance}")
        elif choice == "5":
            expenses = get_expenses(transactions)
            category_data = group_by_category(expenses)
            plot_expense_by_category(category_data)
        elif choice == "6":
            income = get_income(transactions)
            dates = group_by_category(income)
            plot_cashflow(dates, income)
        elif choice == "0":
            print("Выход из программы...")
            break
        else:
            print("Неверный выбор, попробуйте снова.")

def identity_verification(user_name, user_password):
    if

def user():
    while True:
        user_name = input('Введите логин: ')
        user_password = getpass.getpass('Введите пароль: ')
