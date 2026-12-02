import asyncio
from bot import dp, bot
from app.db.engine import init_db
from app.scheduler import check_holidays, reset_flags
from datetime import datetime


async def scheduler():
    last_day = False
    while True:
        now = datetime.now()
        await check_holidays()
        if last_day != now.day:
            await reset_flags()
            last_day = now.day

        await asyncio.sleep(60)


async def main():
    await init_db()

    asyncio.create_task(scheduler())

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
