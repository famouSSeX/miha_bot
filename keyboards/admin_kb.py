from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_admin_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Добавить менеджера")],
            [KeyboardButton(text="Список менеджеров")],
            [KeyboardButton(text="Удалить менеджера")],
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )

def get_delete_managers_keyboard(managers):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    for user_id, username, full_name in managers:
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(text=f"✖ {username} — {full_name}", callback_data=f"delete_{user_id}")
        ])
    return keyboard