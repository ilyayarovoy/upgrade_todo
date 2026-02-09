from sqlalchemy import select, delete, update

from database.session import SessionLocal
from database.models import Task, User


# =========================
# USER
# =========================

async def register_new_user(telegram_id: int, username: str):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()

        if not user:
            session.add(
                User(
                    telegram_id=telegram_id,
                    username=username
                )
            )
            await session.commit()


# =========================
# CREATE
# =========================

async def register_new_task(title: str, telegram_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one()

        task = Task(
            title=title,
            user_id=user.id
        )

        session.add(task)
        await session.commit()


# =========================
# READ
# =========================

async def show_all_tasks_from_db(telegram_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one()

        result = await session.execute(
            select(Task).where(Task.user_id == user.id)
        )

        return result.scalars().all()


# =========================
# TOGGLE (is_done)
# =========================

async def toggle_task_in_db(task_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Task).where(Task.id == task_id)
        )
        task = result.scalar_one()

        task.is_done = not task.is_done

        await session.commit()


# =========================
# DELETE
# =========================

async def delete_task_from_db(task_id: int):
    async with SessionLocal() as session:
        await session.execute(
            delete(Task).where(Task.id == task_id)
        )
        await session.commit()
