from aiogram import Router
from aiogram.types import Message, CallbackQuery


from states.task_states import NewTask
from repositories.crud_process import show_all_tasks_from_db
from keyboard.show_all_task_keyboard import tasks_keyboard



router = Router()

@router.callback_query(lambda c: c.data == "menu:tasks_list")
async def add_task(callback: CallbackQuery):
    telegram_id = callback.from_user.id
    tasks = await show_all_tasks_from_db(telegram_id=telegram_id)
    await callback.message.answer("Твои задачи: \n", reply_markup=tasks_keyboard(tasks=tasks))

