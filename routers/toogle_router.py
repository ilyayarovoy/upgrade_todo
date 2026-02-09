from aiogram import Router
from aiogram.types import Message, CallbackQuery


from states.task_states import NewTask
from repositories.crud_process import show_all_tasks_from_db, toggle_task_in_db
from keyboard.show_all_task_keyboard import tasks_keyboard



router = Router()

@router.callback_query(lambda c: c.data.startswith("toggle:"))
async def toggle_task(callback: CallbackQuery):
    task_id = int(callback.data.split(":")[1])

    await toggle_task_in_db(task_id)

    tasks = await show_all_tasks_from_db(callback.from_user.id)

    await callback.message.edit_reply_markup(
        reply_markup=tasks_keyboard(tasks)
    )
