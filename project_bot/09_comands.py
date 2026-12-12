#Авдотья
import os
import matplotlib
matplotlib.use("Agg")

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import (
    Message,
)
from base import waiting
from menu import menu
from category import cancel_menu
from sum import parse_amount, format_money
from expenses import save_limit, remaining_text
from daily_budget_calculation import daily_budget_text

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


@dp.message(CommandStart())
async def start(message: Message):

    waiting.pop(message.from_user.id, None) #нейросеть, остальное по этому образцу

    await message.answer(
        "💸 Студенческий кошелёк\n\n"
        "Помогу тебе контролировать расходы "
        "и следить за бюджетом!\n\n"
        "Чтобы добавить покупку, просто "
        "отправь её сумму.\n\n"
        "Например: 350\n\n"
        "Или сразу сумму и категорию: 350 еда\n\n"
        "Выбери нужное действие 👇",
        reply_markup=menu
    )

@dp.message(F.text == "➕ Добавить расход")
async def expense_button(message: Message):

    user_id = message.from_user.id

    waiting[user_id] = "amount"

    await message.answer(
        "💳 Сколько стоила покупка?\n\n"
        "Введи сумму в рублях.",
        reply_markup=cancel_menu
    )

@dp.message(F.text == "🎯 Установить лимит")
async def limit_button(message: Message):

    user_id = message.from_user.id

    waiting[user_id] = "limit"

    await message.answer(
        "🎯 Введи свой бюджет на месяц.\n\n"
        "Например: 15000",
        reply_markup=cancel_menu
    )

@dp.message(Command("limit"))
async def limit_command(message: Message):

    parts = message.text.split()

    if len(parts) != 2:

        await message.answer(
            "Пример: /limit 15000"
        )
        return

    limit = parse_amount(parts[1])

    if limit is None:

        await message.answer(
            "Введи положительное целое число до 1 млрд."
        )
        return

    user_id = message.from_user.id

    save_limit(user_id, limit)

    waiting.pop(user_id, None)

    await message.answer(
        f"✅ Твой месячный лимит: {format_money(limit)}\n\n"
        f"{remaining_text(user_id)}\n"
        f"{daily_budget_text(user_id)}",
        reply_markup=menu
    )
