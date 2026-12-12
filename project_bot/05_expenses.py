#Авдотья
import os
import matplotlib
matplotlib.use("Agg")

from datetime import datetime
from aiogram import Bot, Dispatcher, F
from base import db
from sum import format_money

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")

#нейросеть начало
def get_expenses(user_id):
    month = datetime.now().strftime("%Y-%m")

    return db.execute(
        """
        SELECT amount, category FROM expenses
        WHERE user_id = ? AND substr(date, 1, 7) = ?
        """,
        (user_id, month)
    ).fetchall()
#нейросеть конец

def get_total(user_id):
    expenses = get_expenses(user_id)

    return sum(
        amount for amount, category in expenses
    )


#нейросеть начало
def get_limit(user_id):
    result = db.execute(
        "SELECT amount FROM limits WHERE user_id = ?",
        (user_id,)
    ).fetchone()

    if result is None:
        return None

    return result[0]
#нейросеть конец. Остальное по образцу


def save_limit(user_id, limit):
    db.execute(
        "INSERT OR REPLACE INTO limits VALUES (?, ?)",
        (user_id, limit)
    )

    db.commit()


def remaining_text(user_id):
    limit = get_limit(user_id)

    if limit is None:
        return "🎯 Месячный лимит ещё не установлен."

    remaining = limit - get_total(user_id)

    if remaining >= 0:
        return f"💰 Осталось: {format_money(remaining)}"

    return (
        "⚠️ Лимит превышен на "
        f"{format_money(-remaining)}"
    )
