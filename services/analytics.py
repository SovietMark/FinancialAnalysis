def calculate_total(transactions):
    return sum(t[0] for t in transactions)

def group_by_category(transactions):
    result = {}

    for amount, date, category in transactions:
        result[category] = result.get(category, 0) + amount

    return result

def filter_transactions(transactions, *, t_type = None, category = None):
    result = transactions

    if t_type:
        result = [t for t in result if t[4] == t_type]

    if category:
        result = [t for t in result if t[3] == t_type]

    return result

def get_income(transactions):
    return [t for t in transactions if t[2] == 'income']

def get_expenses(transactions):
    return [t for t in transactions if t[2] == 'expense']

def get_balance(transactions):
    income = get_income(transactions)
    expense = get_expenses(transactions)
    return calculate_total(income) - calculate_total(expense)