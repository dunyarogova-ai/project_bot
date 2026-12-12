#Мария
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)

menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="➕ Добавить расход"),
            KeyboardButton(text="💰 Мой баланс")
        ],
        [
            KeyboardButton(text="📊 Статистика"),
            KeyboardButton(text="🎯 Установить лимит")
        ],
        [
            KeyboardButton(text="📋 История покупок"),
            KeyboardButton(text="🗑 Удалить последнюю")
        ],
        [
            KeyboardButton(text="📅 Дневной бюджет")
        ]
    ],
    resize_keyboard=True
)
