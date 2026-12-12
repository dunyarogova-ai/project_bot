#Авдотья
import asyncio
import matplotlib
matplotlib.use("Agg")

from base import dp, waiting
from sum import format_money
from expenses import remaining_text
from daily_budget_calculation import daily_budget_text
from menu import menu
from aiogram import F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    BufferedInputFile
)
from expenses import get_expenses, get_limit
from creating_a_pie_chart import create_chart


@dp.message(Command("month"))
@dp.message(F.text == "📊 Статистика")
async def statistics(message: Message):

    user_id = message.from_user.id

    waiting.pop(user_id, None)

    expenses = get_expenses(user_id)

    if not expenses:

        await message.answer(
            "За этот месяц пока нет покупок.",
            reply_markup=menu
        )
        return

    statistics_dict = {}

    for amount, category in expenses:

        if category not in statistics_dict:
            statistics_dict[category] = 0

        statistics_dict[category] += amount

    total = sum(statistics_dict.values())
    #нейросеть начало

    image_bytes = await asyncio.to_thread(
        create_chart,
        statistics_dict
    )

    photo = BufferedInputFile(
        image_bytes,
        filename="statistics.png"
    )

    await message.answer_photo(
        photo=photo,
        caption="📊 Распределение расходов за месяц",
        reply_markup=menu
    )

    report = "📊 Расходы за месяц\n\n"

    sorted_statistics = sorted(
        statistics_dict.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for category, amount in sorted_statistics:

        percent = amount / total * 100

        bar = "🟦" * int(percent / 10)

        report += (
            f"{category.capitalize()}: "
            f"{format_money(amount)}\n"
            f"{bar} {percent:.1f}%\n\n"
        )

    report += (
        f"💳 Всего потрачено: "
        f"{format_money(total)}\n"
    )

    limit = get_limit(user_id)

    if limit is not None:

        report += (
            f"🎯 Лимит: {format_money(limit)}\n"
        )

    report += remaining_text(user_id)

    report += f"\n{daily_budget_text(user_id)}"

    if len(report) > 4000:

        report = report[:3800] + "\n…\n"

        report += f"Всего: {format_money(total)}\n"
        #нейросеть конец

        report += remaining_text(user_id)

    await message.answer(
        report,
        reply_markup=menu
    )
