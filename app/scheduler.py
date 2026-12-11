from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from aiogram import Bot

from app.repo import get_pending_holidays, mark_sent, reset_sent_flags


async def check_holidays(session: AsyncSession, bot: Bot) -> None:
    now = datetime.now()
    today = now.strftime("%d.%m")
    curr_time = now.strftime("%H:%M")

    holidays = await get_pending_holidays(session, today, curr_time)

    for holiday in holidays:
        try:
            await bot.send_message(
                holiday.user_id,
                f"{holiday.name}\n\n{holiday.message}"
            )
            await mark_sent(session, holiday.id)
        except Exception as ex:
            print(f"Ошибка отправки для user_id={holiday.user_id}: {ex}")


async def reset_flags(session: AsyncSession, today: str) -> None:
    await reset_sent_flags(session, today)
