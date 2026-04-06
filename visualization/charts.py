import matplotlib.pyplot as plt

def plot_expense_by_category(category_dict):
    labels = list(category_dict.keys())
    values = list(category_dict.values())

    if not values:
        print("Нет данных для построения графика")
        return

    plt.figure()
    plt.pie(values, labels=labels, autopct='%1.1f%%')
    plt.title('Expenses by Category')
    plt.show()


def plot_cashflow(dates, balances):
    if not dates or not balances:
        print("Нет данных для построения графика")
        return

    plt.figure()
    plt.plot(dates, balances)
    plt.title('Balance Over Time')
    plt.xlabel('Date')
    plt.ylabel('Balance')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()