from database.connection import get_connection

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()

    users = [
        ('Mark', 1101),
        ('Dima', 2906),
    ]

    for user in users:
        cursor.execute("""
            INSERT OR IGNORE INTO users (name, password)
            VALUES (?, ?)
        """, user)

    categories = [
        ('Food', 'expense'),
        ('Salary', 'income'),
        ('Sport', 'expense'),
        ('Investments', 'expense')
    ]

    for category in categories:
        cursor.execute("""
            INSERT OR IGNORE INTO categories (name, type)
            VALUES (?, ?)
        """, category)

    transactions = [
        (1, 2500, 3, '11.01.2026', 'Спортзал'),
        (1, 15000, 2, '11.01.2026', 'Зарплата'),
        (1, 500, 1, '15.01.2026', 'Обед'),
        (1, 150, 1, '20.01.2026', 'Закуска'),
        (1, 600, 1, '25.01.2026', 'Ужин')
    ]

    for t in transactions:
        cursor.execute("""
            INSERT OR IGNORE INTO transactions (user_id, amount, category_id, date, description)
            VALUES (?, ?, ?, ?, ?)
        """, t)

    conn.commit()
    conn.close()