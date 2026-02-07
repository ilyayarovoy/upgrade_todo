from aiogram.fsm.state import StatesGroup, State

class NewTask(StatesGroup):
    waiting_for_task = State()

