import asyncio
from bot import dp
from data_base import init_db
from scheduler import check_holidays, reset_flags


async def scheduler():
    while True:
        await check_holidays()
        await reset_flags()
        await asyncio.sleep(60)


async def main():
    await init_db()

    asyncio.create_task(scheduler())

    await dp.start_polling()


if __name__ == "__main__":
    asyncio.run(main())
