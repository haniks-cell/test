import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.filters.command import Command, CommandObject, CommandStart

from database.engine import create_db, session_maker
from middlewares.middlewares import DataBaseSession

from handlers.handlers import router
from handlers.br import router as br


# Включаем логирование, чтобы не пропустить важные сообщения
logging.basicConfig(level=logging.INFO)
# Объект бота
bot = Bot(token="7831581649:AAEQfe2xcXp0K08GorUdMs2jQn5vzttaTQg")
# Диспетчер
dp = Dispatcher()

async def on_startup(bot):
    await create_db()

async def main():
    dp.include_router(router)
    dp.include_router(br)
    dp.startup.register(on_startup)
    # await create_db()
    dp.update.middleware(DataBaseSession(session_pool=session_maker))
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())