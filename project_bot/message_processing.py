#Мария
import base
from aiogram import F
from aiogram.types import Message
from base import waiting
from menu import menu
from sum import parse_amount
from expenses import save_limit
from sum import format_money
from expenses import remaining_text
from daily_budget_calculation import daily_budget_text
from category import categories, categories_menu
from actions_with_purchases import save_purchase

#здесь элемент нейросети сильно перемешаны с написаным нами кодом
@base.dp.message(F.text)
async def add_expense(message: Message):

    user_id = message.from_user.id

    text = message.text.strip()

    state = waiting.get(user_id)

    if text == "❌ Отмена":

        waiting.pop(user_id, None)

        await message.answer(
            "Действие отменено.",
            reply_markup=menu
        )
        return

    if state == "limit":

        limit = parse_amount(text)

        if limit is None:

            await message.answer(
                "Введи положительное целое число до 1 млрд."
            )
            return

        save_limit(user_id, limit)

        waiting.pop(user_id, None)

        await message.answer(
            f"✅ Месячный лимит: {format_money(limit)}\n\n"
            f"{remaining_text(user_id)}\n"
            f"{daily_budget_text(user_id)}",
            reply_markup=menu
        )
        return

    if isinstance(state, tuple) and state[0] == "category":

        if text not in categories:

            await message.answer(
                "Выбери категорию с помощью кнопок.",
                reply_markup=categories_menu
            )
            return

        amount = state[1]

        category = categories[text]

        await save_purchase(
            message,
            amount,
            category
        )
        return

    if state == "amount":

        amount = parse_amount(text)

        if amount is None:

            await message.answer(
                "Введи положительное целое число до 1 млрд."
            )
            return

        waiting[user_id] = ("category", amount)

        await message.answer(
            f"💳 Покупка на {format_money(amount)}.\n\n"
            "Выбери категорию 👇",
            reply_markup=categories_menu
        )
        return

    if state is None:

        amount = parse_amount(text)

        if amount is not None:

            waiting[user_id] = ("category", amount)

            await message.answer(
                f"💳 Покупка на {format_money(amount)}.\n\n"
                "Выбери категорию 👇",
                reply_markup=categories_menu
            )
            return

    parts = text.split(maxsplit=1)

    if len(parts) != 2:

        await message.answer(
            "Введи сумму покупки.\n"
            "Например: 350\n\n"
            "Или сумму и категорию: 350 еда",
            reply_markup=menu
        )
        return

    amount = parse_amount(parts[0])

    if amount is None:

        await message.answer(
            "Введи корректную сумму до 1 млрд.",
            reply_markup=menu
        )
        return

    category = parts[1].strip().lower()

    if not category or len(category) > 50:

        await message.answer(
            "Введи название категории до 50 символов.",
            reply_markup=menu
        )
        return

    await save_purchase(
        message,
        amount,
        category
    )
