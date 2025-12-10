from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from database import is_admin, add_manager, remove_manager, list_managers
from keyboards.admin_kb import get_admin_keyboard, get_delete_managers_keyboard
from states import AdminStates
from config import REPORT_CHAT_ID
from aiogram import Bot
from handlers.shift_flow import send_report  # Импорт безопасной функции

router = Router()

@router.message(Command("admin"))
async def admin_menu(message: Message, state: FSMContext):
    if not await is_admin(message.from_user.id):
        await message.answer("Доступ запрещён.")
        return
    await state.set_state(AdminStates.admin_menu)
    await message.answer("Админ-панель:", reply_markup=get_admin_keyboard())

@router.message(AdminStates.admin_menu, F.text == "Добавить менеджера")
async def add_manager_prompt(message: Message, state: FSMContext):
    await state.set_state(AdminStates.adding_manager)
    await message.answer("Перешлите мне сообщение от человека или отправьте ID / @username.")

@router.message(AdminStates.adding_manager)
async def add_manager_handler(message: Message, state: FSMContext, bot: Bot):
    user_id = None
    username = None
    full_name = None
    if message.forward_from:
        user_id = message.forward_from.id
        username = message.forward_from.username
        full_name = message.forward_from.full_name
    elif message.text.isdigit():
        user_id = int(message.text)
        chat = await bot.get_chat(user_id)
        username = chat.username
        full_name = chat.full_name
    else:
        await message.answer("Неверный формат. Используйте пересланное сообщение или ID.")
        return
    
    await add_manager(user_id, username, full_name, message.from_user.id)
    text = f"Новый менеджер добавлен\n@{username} ({full_name})\nДобавил: @{message.from_user.username}"
    await send_report(bot, text)
    await message.answer("Менеджер добавлен.")
    await state.set_state(AdminStates.admin_menu)

@router.message(AdminStates.admin_menu, F.text == "Список менеджеров")
async def list_managers_handler(message: Message):
    managers = await list_managers()
    if not managers:
        await message.answer("Нет менеджеров.")
        return
    text = f"Список менеджеров ({len(managers)}):\n"
    for i, (user_id, username, full_name) in enumerate(managers, 1):
        text += f"{i}. @{username} — {full_name}\n"
    await message.answer(text)

@router.message(AdminStates.admin_menu, F.text == "Удалить менеджера")
async def delete_manager_prompt(message: Message, state: FSMContext):
    managers = await list_managers()
    if not managers:
        await message.answer("Нет менеджеров для удаления.")
        return
    await state.set_state(AdminStates.deleting_manager)
    await message.answer("Выберите менеджера для удаления:", reply_markup=get_delete_managers_keyboard(managers))

@router.callback_query(F.data.startswith("delete_"))
async def delete_manager_callback(callback: CallbackQuery, state: FSMContext, bot: Bot):
    user_id = int(callback.data.split("_")[1])
    managers = await list_managers()
    for m_id, username, full_name in managers:
        if m_id == user_id:
            await remove_manager(user_id)
            text = f"Менеджер удалён\n@{username} ({full_name})\nУдалил: @{callback.from_user.username}"
            await send_report(bot, text)
            await callback.message.answer("Менеджер удалён.")
            break
    await state.set_state(AdminStates.admin_menu)
    await callback.answer()

@router.message(AdminStates.admin_menu, F.text == "Назад")
async def exit_admin(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Вы вышли из админ-панели. /start для смены.")