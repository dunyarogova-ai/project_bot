#Мария
from datetime import datetime
from aiogram import F
from aiogram.types import Message
from base import dp, db, waiting
from sum import format_money
from smart_notifications import check_budget
from expenses import remaining_text
from daily_budget_calculation import daily_budget_text
from menu import menu

@dp.message(F.text == "📋 История покупок")
async def history(message: Message):

    user_id = message.from_user.id

    waiting.pop(user_id, None)

    purchases = db.execute(
        """
        SELECT amount, category, date
        FROM expenses
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 10
        """,
        (user_id,)
    ).fetchall()

    if not purchases:

        await message.answer(
            "История пока пустая.",
            reply_markup=menu
        )
        return

    report = "📋 Последние покупки:\n\n"

    for amount, category, date in purchases:

        report += (
            f"• {date} | {category} | "
            f"{format_money(amount)}\n"
        )

    await message.answer(
        report,
        reply_markup=menu
    )

@dp.message(F.text == "🗑 Удалить последнюю")
async def delete_expense(message: Message):

    user_id = message.from_user.id

    waiting.pop(user_id, None)

    purchase = db.execute(
        """
        SELECT id, amount, category FROM expenses
        WHERE user_id = ?
        ORDER BY id DESC LIMIT 1
        """,
        (user_id,)
    ).fetchone()

    if purchase is None:

        await message.answer(
            "Нет покупок для удаления.",
            reply_markup=menu
        )
        return

    purchase_id, amount, category = purchase

    db.execute(
        """
        DELETE FROM expenses
        WHERE id = ? AND user_id = ?
        """,
        (purchase_id, user_id)
    )

    db.commit()

    await message.answer(
        "🗑 Покупка удалена!\n\n"
        f"{category}: {format_money(amount)}\n\n"
        f"{remaining_text(user_id)}\n"
        f"{daily_budget_text(user_id)}",
        reply_markup=menu
    )

async def save_purchase(message, amount, category):

    user_id = message.from_user.id

    date = datetime.now().strftime("%Y-%m-%d")

    db.execute(
        """
        INSERT INTO expenses
        (user_id, amount, category, date)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, amount, category, date)
    )

    db.commit()

    waiting.pop(user_id, None)

    answer = (
        "✅ Покупка сохранена!\n\n"
        f"💳 Сумма: {format_money(amount)}\n"
        f"📁 Категория: {category}\n"
        f"📅 Дата: {date}\n\n"
        f"{remaining_text(user_id)}\n"
    )

    daily_text = daily_budget_text(user_id)

    if daily_text:

        answer += daily_text + "\n"

    answer += (
        "\nМожешь сразу ввести сумму следующей покупки."
    )

    await message.answer(
        answer,
        reply_markup=menu
    )

    await check_budget(message)
