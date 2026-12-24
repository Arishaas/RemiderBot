from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Holidays


async def add_holidays(
        session: AsyncSession,
        name: str,
        user_id: int,
        date: int,
        time: int,
        message: str
) -> None:
    holiday = Holidays(
        user_id=user_id,
        name=name,
        date=date,
        time=time,
        message=message
    )
    session.add(holiday)
    await session.commit()


async def get_holidays(session: AsyncSession, user_id: int) -> list[Holidays]:
    result = await session.execute(
        select(Holidays).where(Holidays.user_id == user_id)
    )
    return result.scalars().all()


async def delete_holiday(session: AsyncSession, user_id: int, holiday_id: int) -> None:
    await session.execute(
        delete(Holidays).where(
            Holidays.id == holiday_id,
            Holidays.user_id == user_id
        )
    )
    await session.commit()


async def get_pending_holidays(session: AsyncSession, today: str, curr_time: str) -> list[Holidays]:
    result = await session.execute(
        select(Holidays).where(
            Holidays.date == today,
            Holidays.time <= curr_time,
            Holidays.sent == 0
        )
    )
    return result.scalars().all()


async def mark_sent(session: AsyncSession, holiday_id: int) -> None:
    await session.execute(
        update(Holidays).where(Holidays.id == holiday_id).values(sent=1)
    )
    await session.commit()


async def reset_sent_flags(session: AsyncSession, today: str) -> None:
    await session.execute(
        update(Holidays).where(Holidays.date == today).values(sent=0)
    )
    await session.commit()


async def holidays_exist(session: AsyncSession, user_id: int, name: str, date: str) -> bool:
    result = await session.execute(
        select(Holidays.id).where(
            Holidays.user_id == user_id,
            Holidays.name == name,
            Holidays.date == date,
        ).limit(1)
    )
    return result.scalar_one_or_none() is not None
