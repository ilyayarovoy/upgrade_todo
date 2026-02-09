import asyncio
from aiogram import Bot, Dispatcher

from routers import start_router, add_task_router, show_all_tasks_router, toogle_router, delete_task_router


TOKEN = "8281499015:AAEy3V6bxM2I3XoKBpw2cRtMObJoTPqTTQs"

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router.router)
    dp.include_router(add_task_router.router)
    dp.include_router(show_all_tasks_router.router)
    dp.include_router(toogle_router.router)
    dp.include_router(delete_task_router.router)


    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())


