import pandas as pd
from sqlalchemy import create_engine
import time
from sqlalchemy.exc import OperationalError

# Налаштування підключення (має збігатися з docker-compose)
DB_URL = "mysql+mysqlconnector://user:password@localhost:3306/my_database"


def fetch_data():
    engine = create_engine(DB_URL)
    max_retries = 10
    delay = 10

    for attempt in range(1, max_retries + 1):
        try:
            print(f"Спроба підключення {attempt}/{max_retries}...")
            # Читаємо дані через SQLAlchemy та Pandas
            df = pd.read_sql("SELECT * FROM titanic", con=engine)

            print("\nУспіх! Дані отримано.")
            print(f"Кількість рядків: {len(df)}")
            print(f"Кількість колонок: {len(df.columns)}")
            print("\nПерші 5 рядків:")
            print(df.head())
            return  # Вихід, якщо все успішно

        except Exception as e:
            print(f"Помилка: База ще не готова або таблиця пуста. Чекаємо {delay} сек...")
            time.sleep(delay)

    print("Не вдалося підключитися після 10 спроб.")


if __name__ == "__main__":
    fetch_data()