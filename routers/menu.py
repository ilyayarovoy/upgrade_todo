from aiogram import Router
from aiogram.types import CallbackQuery, Message

from aiogram.fsm.context import FSMContext


from states.tasks_states import NewTask
from repositories.crud_operation import register_new_task, show_all_tasks_from_db
from keyboards.show_all_task_keyboard import tasks_keyboard


router = Router()


@router.callback_query(lambda c: c.data == "menu:add")
async def add_task(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("Введите задачу")
    await state.set_state(NewTask.waiting_for_task)
    await callback.answer()

@router.message(NewTask.waiting_for_task)
async def get_new_task(message: Message, state: FSMContext):
    telegram_id = message.from_user.id
    await state.update_data(new_task=message.text)
    data = await state.get_data()
    await register_new_task(data=data, telegram_id=telegram_id)
    await message.answer(f'Задача "{data["new_task"]}" добавлена')

@router.callback_query(lambda c: c.data == "menu:all_tasks")
async def get_all_task(callback: CallbackQuery):
    telegram_id = callback.from_user.id
    tasks = await show_all_tasks_from_db(telegram_id=telegram_id)

    if not tasks:
        await callback.message.answer(f"{callback.from_user.username} у вас пока нет задач")
        await callback.answer()
    else:
        await callback.message.answer(
            "Твои задачи:", reply_markup=tasks_keyboard(tasks)
        )


@router.callback_query(lambda c: c.data == "noop")
async def noop(callback: CallbackQuery):
    await callback.answer()


