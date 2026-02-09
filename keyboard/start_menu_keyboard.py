from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def start_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="➕ Добавить задачу", callback_data="menu:add_task"),
    )
    builder.row(
        InlineKeyboardButton(text="📄 Мои задачи", callback_data="menu:tasks_list"),
    )

    return builder.as_markup()

