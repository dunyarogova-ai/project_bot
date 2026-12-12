#Авдотья
import os
import calendar
import matplotlib
matplotlib.use("Agg")

from datetime import datetime
from aiogram import Bot, Dispatcher, F
from expenses import get_limit, get_total
from sum import format_money

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


def days_remaining():
    today = datetime.now()

    days_in_month = calendar.monthrange(
        today.year,
        today.month
    )[1]

    remaining_days = days_in_month - today.day + 1

    return remaining_days

def get_daily_budget(user_id):
    limit = get_limit(user_id)

    if limit is None:
        return None

    total = get_total(user_id)

    remaining = limit - total

    days = days_remaining()

    daily = max(0, remaining) // days

    return daily

def daily_budget_text(user_id):
    daily = get_daily_budget(user_id)

    if daily is None:
        return ""

    return (
        f"📅 Доступно в среднем на день: "
        f"{format_money(daily)}"
    )
