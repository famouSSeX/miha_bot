from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu(started_tasks: dict):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    keyboard.inline_keyboard.append([InlineKeyboardButton(text="Смена открыта", callback_data="open_shift")])
    
    # Ночные чаты
    if "night_chats" not in started_tasks or started_tasks["night_chats"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Начать ночные чаты", callback_data="start_night_chats")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Закончить ночные чаты", callback_data="finish_night_chats")])
    
    # Утренние заказы
    if "morning_orders" not in started_tasks or started_tasks["morning_orders"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Начать утренние заказы", callback_data="start_morning_orders")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Закончить утренние заказы", callback_data="finish_morning_orders")])
    
    # Возвраты
    if "returns" not in started_tasks or started_tasks["returns"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Начать работу с возвратами", callback_data="start_returns")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Закончить работу с возвратами", callback_data="finish_returns")])
    
    # Оплата
    if "payments" not in started_tasks or started_tasks["payments"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Начать снять оплату", callback_data="start_payments")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Закончить снять оплату", callback_data="finish_payments")])
    
    # Спам
    if "spam" not in started_tasks or started_tasks["spam"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Начать холодный спам", callback_data="start_spam")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Закончить холодный спам", callback_data="finish_spam")])
    
    # Объявление
    if "announcement" not in started_tasks or started_tasks["announcement"].get("end"):
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Выложить объявление", callback_data="start_announcement")])
    else:
        keyboard.inline_keyboard.append([InlineKeyboardButton(text="Отправить ссылку на объявление", callback_data="finish_announcement")])
    
    keyboard.inline_keyboard.append([InlineKeyboardButton(text="Смена закрыта", callback_data="close_shift")])
    return keyboard