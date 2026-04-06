from database.connection import get_connection

class TransactionRepository:

    def __init__(self):
        self.conn = get_connection()
        self.cursor = self.conn.cursor()

    def add_transaction(self, user_id, category_id, amount, date, description = None):
        self.cursor.execute("""
        INSERT INTO transactions (user_id, category_id, amount, date, description)
        VALUES (?, ?, ?, ?, ?)
        """, (user_id, category_id, amount, date, description))

        self.conn.commit()

    def get_user_transactions(self, user_id):
        self.cursor.execute("""
        SELECT t.amount, t.date, c.name
        FROM transactions t
        JOIN categories c ON t.category_id = c.id
        WHERE t.user_id = ?
        """, (user_id,))

        return self.cursor.fetchall()

    def close(self):
        self.conn.close()