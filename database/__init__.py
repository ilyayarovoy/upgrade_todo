import asyncio

from database.session import engine
from database.base import Base

from database import models


async def init_database():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(init_database())