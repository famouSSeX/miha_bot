import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from handlers import start, shift_flow, admin_panel, common
from config import BOT_TOKEN

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    
    dp.include_routers(
        start.router,
        shift_flow.router,
        admin_panel.router,
        common.router
    )
    
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())