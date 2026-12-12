#Мария
import os
import matplotlib
matplotlib.use("Agg")

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
)
from base import waiting
from menu import menu
from expenses import get_limit, get_total, remaining_text
from sum import format_money
from daily_budget_calculation import daily_budget_text, days_remaining

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


@dp.message(Command("balance"))
@dp.message(F.text == "💰 Мой баланс")
#нейросеть начало
async def balance(message: Message):

    user_id = message.from_user.id

    waiting.pop(user_id, None)

    limit = get_limit(user_id)
    total = get_total(user_id)

    if limit is None:

        await message.answer(
            "Сначала установи месячный лимит.",
            reply_markup=menu
        )
        return

    percent = total / limit * 100

    filled = min(10, int(percent / 10))

    if percent >= 100:

        color = "🟥"

    elif percent >= 80:

        color = "🟨"

    else:

        color = "🟩"

    bar = color * filled + "⬜" * (10 - filled)

    await message.answer(
        "💰 Твой бюджет\n\n"
        f"Лимит: {format_money(limit)}\n"
        f"Потрачено: {format_money(total)}\n"
        f"{remaining_text(user_id)}\n\n"
        f"{bar}\n"
        f"Использовано: {percent:.1f}% бюджета\n\n"
        f"📅 Осталось дней: {days_remaining()}\n"
        f"{daily_budget_text(user_id)}",
        reply_markup=menu
    )
    #нейросеть конец
