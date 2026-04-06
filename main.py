from database.schema import create_tables
from database.seed import seed_data
from ui.console import user

def main():
    create_tables()
    seed_data()
    user()

if __name__ == "__main__":
    main()