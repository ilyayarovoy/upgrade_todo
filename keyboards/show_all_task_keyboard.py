from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def tasks_keyboard(tasks):
    builder = InlineKeyboardBuilder()

    for task in tasks:
        status = "✅" if task.is_done else "⬜"
        toggle_icon = "↩" if task.is_done else "✅"

        builder.row(
            InlineKeyboardButton(
                text=f"{status} {task.title}",
                callback_data="noop"   # просто текст
            ),
            InlineKeyboardButton(
                text=toggle_icon,
                callback_data=f"toggle:{task.id}"
            ),
            InlineKeyboardButton(
                text="❌",
                callback_data=f"delete:{task.id}"
            ),
        )
    builder.row(
        InlineKeyboardButton(text="➕ Добавить задачу", callback_data="menu:add")
    )

    return builder.as_markup()
