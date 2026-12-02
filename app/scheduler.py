import aiosqlite
from datetime import datetime
from app.config import DB_PASSWORD
from bot import bot


async def check_holidays():
    now = datetime.now()
    today = now.strftime("%d.%m")
    curr_time = now.strftime("%H:%M")

    async with aiosqlite.connect(DB_PASSWORD) as db:
        cursor = await db.execute("""
            SELECT id, user_id, name, message
            FROM base_of_holidays
            WHERE date = ? AND time <= ? AND sent = 0
        """, (today, curr_time))

        events = await cursor.fetchall()

        for event_id, user_id, name, message in events:
            await bot.send_message(user_id, f"{name}\n{message}")

            await db.execute(
                "UPDATE base_of_holidays SET sent = 1 WHERE id = ?",
                (event_id,)
            )

        await db.commit()


async def reset_flags():
    today = datetime.now().strftime("%d.%m")

    async with aiosqlite.connect(DB_PASSWORD) as db:
        await db.execute(
            "UPDATE base_of_holidays SET sent = 0 WHERE date = ?"
        )

    await db.commit()
