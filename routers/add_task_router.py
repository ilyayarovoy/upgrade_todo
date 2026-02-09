from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states.task_states import NewTask
from repositories.crud_process import register_new_task



router = Router()

@router.callback_query(lambda c: c.data == "menu:add_task")
async def add_task(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите задачу")
    await state.set_state(NewTask.waiting_for_task)
    await callback.answer()

@router.message(NewTask.waiting_for_task)
async def get_new_task_from_user_msg(message: Message, state: FSMContext):
    await state.update_data(new_task=message.text)
    data = await state.get_data()
    telegram_id = message.from_user.id
    new_task = data["new_task"]
    await register_new_task(telegram_id=telegram_id, title=new_task)
    await message.answer(f"🫡 Задача '{new_task}' добавлена!")