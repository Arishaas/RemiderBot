from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

BTN_LIST = "📋 Список"
BTN_ADD = "📅➕ Добавить событие"
BTN_DELETE = "❌🗑 Удалить событие"
BTN_CANCEL = "❌ Отмена"

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=BTN_LIST)],
        [KeyboardButton(text=BTN_ADD)],
        [KeyboardButton(text=BTN_DELETE)],
        [KeyboardButton(text=BTN_CANCEL)],
    ],
    resize_keyboard=True,
)
