#Мария
import os
import matplotlib
matplotlib.use("Agg")

from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


categories = {
    "🍔 Еда": "еда",
    "🚇 Транспорт": "транспорт",
    "📚 Учёба": "учёба",
    "👕 Одежда": "одежда",
    "🎬 Развлечения": "развлечения",
    "🏠 Жильё": "жильё",
    "🛒 Продукты": "продукты",
    "💊 Здоровье": "здоровье",
    "📦 Другое": "другое"
}

categories_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🍔 Еда"),
            KeyboardButton(text="🚇 Транспорт")
        ],
        [
            KeyboardButton(text="📚 Учёба"),
            KeyboardButton(text="👕 Одежда")
        ],
        [
            KeyboardButton(text="🎬 Развлечения"),
            KeyboardButton(text="🏠 Жильё")
        ],
        [
            KeyboardButton(text="🛒 Продукты"),
            KeyboardButton(text="💊 Здоровье")
        ],
        [
            KeyboardButton(text="📦 Другое"),
            KeyboardButton(text="❌ Отмена")
        ]
    ],
    resize_keyboard=True
)

cancel_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="❌ Отмена")]
    ],
    resize_keyboard=True
)
