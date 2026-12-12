#Авдотья
import os
import matplotlib
matplotlib.use("Agg")

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
)
from base import waiting
from expenses import get_limit, get_total, remaining_text
from menu import menu
from daily_budget_calculation import days_remaining, get_daily_budget
from sum import format_money

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


@dp.message(Command("daily"))
@dp.message(F.text == "📅 Дневной бюджет")
async def daily_budget(message: Message):

    user_id = message.from_user.id

    waiting.pop(user_id, None)

    limit = get_limit(user_id)

    if limit is None:

        await message.answer(
            "🎯 Сначала установи месячный лимит.",
            reply_markup=menu
        )
        return

    total = get_total(user_id)

    remaining = limit - total

    days = days_remaining()

    daily = get_daily_budget(user_id)

    report = (
        "📅 Твой дневной бюджет\n\n"
        f"🎯 Месячный лимит: {format_money(limit)}\n"
        f"💳 Потрачено: {format_money(total)}\n"
        f"{remaining_text(user_id)}\n\n"
        f"📆 Дней до конца месяца: {days}\n\n"
        f"💰 Доступно в среднем на день: "
        f"{format_money(daily)}\n\n"
    )

    if remaining < 0:

        report += (
            "⚠️ Текущий лимит превышен. "
            "Проверь свой бюджет и оставшиеся "
            "необходимые расходы."
        )

    elif remaining == 0:

        report += (
            "Месячный лимит полностью использован."
        )

    else:

        report += (
            "Эта сумма — ориентир для планирования "
            "расходов до конца месяца."
        )

    await message.answer(
        report,
        reply_markup=menu
    )
