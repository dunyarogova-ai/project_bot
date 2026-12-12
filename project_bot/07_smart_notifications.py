#Авдотья
import os
import matplotlib
matplotlib.use("Agg")

from datetime import datetime
from aiogram import Bot, Dispatcher, F
from base import db
from expenses import get_total, get_limit, remaining_text
from sum import format_money
from daily_budget_calculation import daily_budget_text

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


async def check_budget(message):

    #нейросеть начало
    user_id = message.from_user.id

    limit = get_limit(user_id)
    total = get_total(user_id)
#нейросеть конец
    
    if limit is None:
        return

    month = datetime.now().strftime("%Y-%m")

    percent = total / limit * 100

    thresholds = [100, 80, 50]

    for threshold in thresholds:

        if percent < threshold:
            continue

        #по образцу нейросети
        notification = db.execute(
            """
            SELECT threshold FROM notifications
            WHERE user_id = ?
            AND month = ?
            AND threshold = ?
            """,
            (user_id, month, threshold)
        ).fetchone()

        if notification is not None:
            continue

        if threshold == 100:

            if total > limit:

                text = (
                    "🚨 Месячный лимит превышен!\n\n"
                    f"Превышение: "
                    f"{format_money(total - limit)}"
                )

            else:

                text = (
                    "🚨 Достигнут месячный "
                    "лимит расходов!"
                )

        elif threshold == 80:

            text = (
                "⚠️ Внимание!\n\n"
                "Использовано не менее 80% "
                "месячного бюджета."
            )

        else:

            text = (
                "📢 Использовано не менее "
                "половины месячного бюджета."
            )

        text += (
            f"\n\n💳 Потрачено: {format_money(total)}"
            f"\n🎯 Лимит: {format_money(limit)}"
            f"\n📊 Использовано: {percent:.1f}%"
            f"\n{remaining_text(user_id)}"
            f"\n{daily_budget_text(user_id)}"
        )

        await message.answer(text)

        for passed in thresholds:

            if passed <= threshold:

                db.execute(
                    """
                    INSERT OR IGNORE INTO notifications
                    VALUES (?, ?, ?)
                    """,
                    (user_id, month, passed)
                )

        db.commit()

        return
