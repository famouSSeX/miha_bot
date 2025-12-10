from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from database import is_manager, init_db
from keyboards.manager_kb import get_main_menu
from states import ShiftStates

router = Router()

@router.startup()
async def on_startup():
    await init_db()

@router.message(Command("start"))
async def start_handler(message: Message, state: FSMContext):
    if not await is_manager(message.from_user.id):
        await message.answer("Вы не являетесь менеджером. Обратитесь к администратору.")
        return
    await state.set_state(ShiftStates.shift_menu)
    await state.update_data(tasks={}, shift_start=None)
    await message.answer("Меню смены. Вы можете запускать действия параллельно:", reply_markup=get_main_menu({}))

@router.message(Command("myid"))
async def myid_handler(message: Message):
    await message.answer(f"Ваш Telegram ID: {message.from_user.id}")