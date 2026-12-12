#Мария
import asyncio
import os
import sqlite3
import matplotlib
matplotlib.use("Agg")

from aiogram import Bot, Dispatcher, F

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")

db = sqlite3.connect(os.getenv("DB_PATH", "expenses.db"))

db.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        amount INTEGER,
        category TEXT,
        date TEXT
    )
""")

db.execute("""
    CREATE TABLE IF NOT EXISTS limits (
        user_id INTEGER PRIMARY KEY,
        amount INTEGER
    )
""")

db.execute("""
    CREATE TABLE IF NOT EXISTS notifications (
        user_id INTEGER,
        month TEXT,
        threshold INTEGER,
        PRIMARY KEY (user_id, month, threshold)
    )
""")

db.commit()

waiting = {}

async def main():

    print("Бот успешно запущен!")

    try:

        await dp.start_polling(
            bot,
            handle_as_tasks=False
        )

    finally:

        db.close()

if __name__ == "__main__":
    asyncio.run(main())
