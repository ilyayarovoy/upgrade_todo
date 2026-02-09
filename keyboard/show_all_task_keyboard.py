from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from repositories.crud_process import show_all_tasks_from_db

def tasks_keyboard(tasks):
    builder = InlineKeyboardBuilder()

    for i, task in enumerate(tasks):
        status = "✅" if task.is_done else ""
        toggle_icon = "↩" if task.is_done else "✅"

        # строка только текст (широкая)
        builder.row(
            InlineKeyboardButton(
                text=f"{i + 1}. {status} {task.title}",
                callback_data="noop"
            )
        )

        # строка с маленькими кнопками
        builder.row(
            InlineKeyboardButton(text=toggle_icon, callback_data=f"toggle:{task.id}"),
            InlineKeyboardButton(text="❌", callback_data=f"delete:{task.id}")
        )

    return builder.as_markup()