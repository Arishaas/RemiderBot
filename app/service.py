from sqlalchemy.ext.asyncio import AsyncSession
from app.repo import get_holidays


async def get_user_holiday_count(session: AsyncSession, user_id: int) -> int:
    holidays = await get_holidays(session, user_id)
    return len(holidays)

MAX_HOLIDAYS = 50


async def can_add_holiday(session: AsyncSession, user_id: int) -> bool:
    count = await get_user_holiday_count(session, user_id)
    return count < MAX_HOLIDAYS
