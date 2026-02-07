from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from repositories.crud_operation import register_new_user
from keyboards.main_menu import main_menu_keyboard



router = Router()



@router.message(Command('start'))
async def start_handler(message: Message):
    telegram_id = message.from_user.id
    username = message.from_user.username or message.from_user.first_name
    await message.answer(f"Привет! {username}", reply_markup=main_menu_keyboard())
    await register_new_user(telegram_id, username)

@router.message(Command('menu'))
async def menu_handler(message: Message):
    username = message.from_user.username or message.from_user.first_name
    await message.answer(f"Что сделать?", reply_markup=main_menu_keyboard())