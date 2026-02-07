import asyncio
from database.base import Base
from database.session import SessionLocal
from sqlalchemy import select
from database.models import Task, User

from keyboards.show_all_task_keyboard import tasks_keyboard


async def register_new_user(telegram_id, username):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()
        if not user:
            new_user = User(telegram_id=telegram_id, username=username)
            session.add(new_user)
            await session.commit()


async def register_new_task(data, telegram_id):
    async with SessionLocal() as session:
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        user = result.scalar_one()

        new_task = Task(
            title=data["new_task"],
            user_id=user.id
        )

        session.add(new_task)
        await session.commit()


async def show_all_tasks_from_db(telegram_id):
    async with SessionLocal() as session:
        result = await session.execute(select(User).where(User.telegram_id == telegram_id))
        user = result.scalar_one()

        tasks = await  session.execute(select(Task).where(Task.user_id == user.id))
        tasks = tasks.scalars().all()
        return tasks






async def delete_current_task(data, telegram_id):
    async with SessionLocal() as session:
        pass






