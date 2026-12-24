import asyncio
from datetime import datetime
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.db.engine import engine, AsyncSessionLocal
from app.scheduler import check_holidays, reset_flags
from config import BOT_TOKEN
from app.db.models import Base
from app.seed_data import seed_papa_holidays
from app.middlewares import DbSessionMiddleware
from app.handlers import router

import logging

logging.basicConfig(level=logging.INFO)


async def init_db() -> None:
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as session:
        await seed_papa_holidays(session)


async def scheduler_loop(bot: Bot) -> None:
    last_day = False
    while True:
        now = datetime.now()
        today = now.strftime("%d.%m")

        async with AsyncSessionLocal() as session:
            await check_holidays(session, bot)

            if last_day != now.day:
                await reset_flags(session, today)
                last_day = now.day
        await asyncio.sleep(60)


async def main():
    await init_db()
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    dp.update.middleware(DbSessionMiddleware())
    dp.include_router(router)

    asyncio.create_task(scheduler_loop(bot))

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
