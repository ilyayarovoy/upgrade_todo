import asyncio
from aiogram import Bot, Dispatcher

from routers import start, menu


TOKEN = "8281499015:AAEy3V6bxM2I3XoKBpw2cRtMObJoTPqTTQs"

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(menu.router)


    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())