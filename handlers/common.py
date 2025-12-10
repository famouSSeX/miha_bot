from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

router = Router()

@router.message()
async def unknown(message: Message, state: FSMContext):
    await message.answer("Пожалуйста, используйте кнопки или команды.")