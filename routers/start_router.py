from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from keyboard.start_menu_keyboard import start_menu
from repositories.crud_process import register_new_user


router = Router()

@router.message(Command("start"))
async def start_handler(message: Message):
    telegram_id = message.from_user.id
    username = message.from_user.username or message.from_user.first_name
    await message.answer(f"Привет! {username}", reply_markup=start_menu())
    await register_new_user(telegram_id, username) #Отпрвка в БД