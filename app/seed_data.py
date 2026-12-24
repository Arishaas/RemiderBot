from sqlalchemy.ext.asyncio import AsyncSession
from app.repo import add_holidays, holidays_exist
from holiday_base import base_of_holidays
from config import PAPA_ID


async def seed_papa_holidays(session: AsyncSession) -> None:
    for h in base_of_holidays:
        exists = await holidays_exist(session, PAPA_ID, h["name"], h["date"])
        if not exists:
            await add_holidays(
                session,
                user_id=PAPA_ID,
                name=h["name"],
                date=h["date"],
                time=h["time"],
                message=h["message"],
            )
