import aiosqlite
from app.config import DB_PASSWORD, PAPA_ID
from holiday_base import base_of_holidays


async def init_db():
    async with aiosqlite.connect(DB_PASSWORD) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS holidays (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT,
            date TEXT,
            time TEXT,
            message TEXT,
            sent INTEGER DEFAULT 0
        )
        """)

        for h in base_of_holidays:
            await db.execute(
                """INSERT INTO holidays (user_id, name, date, time, message)
                 VALUES (?, ?, ?, ?, ?)""",
                (PAPA_ID, h["name"].lower(), h["date"], h["time"], h["message"])
                )

        await db.commit()


async def add_holiday(user_id, name, date, time, message):
    async with aiosqlite.connect(DB_PASSWORD) as db:
        await db.execute(
            """INSERT INTO holidays (user_id, name, date, time, message)
               VALUES (?, ?, ?, ?, ?)""",
            (user_id, name, date, time, message)
        )
        await db.commit()


async def get_holidays(user_id):
    async with aiosqlite.connect(DB_PASSWORD) as db:
        cursor = await db.execute(
            "SELECT id, name, date, time FROM hoidays WHERE user_id = ?",
            (user_id,)
        )
        return await cursor.fetchall()


async def delete_holiday(user_id, holiday_id):
    async with aiosqlite.connect(DB_PASSWORD) as db:
        await db.execute(
            "DELETE FROM holidays WHERE id = ? AND user_id = ?",
            (holiday_id, user_id)
        )
        await db.commit()
