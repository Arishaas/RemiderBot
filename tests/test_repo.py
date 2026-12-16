import pytest
import pytest_asyncio
from app.repo import (
add_holidays,
delete_holiday,
get_holidays,
get_pending_holidays,
holidays_exist,
mark_sent,
reset_sent_flags
)

USER_ID = 111222333
OTHER_USER_ID = 999888777


async def _add(session, **kwargs):
    defaults = {
        "user_id": USER_ID,
        "name": "Тест",
        "date": "01.01",
        "time": "10:00",
        "message": "Приветик!",
    }
    defaults.update(kwargs)
    await add_holidays(session, **defaults)


@pytest.mark.asyncio
async def test_and_get_holidays(session):
    await _add(session, name="Новый год", date="01.01")
    holidays = await get_holidays(session, USER_ID)
    assert len(holidays) == 1
    assert holidays[0].name == "Новый год"


@pytest.mark.asyncio
async def test_get_holiday_empty(session):
    holiday = await get_holidays(session, USER_ID)
    assert holiday == []


@pytest.mark.asyncio
async def test_get_holidays_isolation(session):
    await _add(session, user_id=USER_ID, name="Мой")
    await _add(session, user_id=OTHER_USER_ID, name="Чужой")

    my = get_holidays(session, USER_ID)
    assert len(my) == 1
    assert my[0].name == "Мой"


@pytest.mark.asyncio
async def test_delete_holiday(session):
    await _add(session)
    holidays = await get_holidays(session, USER_ID)
    holiday_id = holidays[0].id

    await delete_holiday(session, USER_ID, holiday_id)

    after = await get_holidays(session, USER_ID)
    assert len(after) == 0


@pytest.mark.asyncio
async def test_delete_other_user_holiday(session):
    await _add(session, user_id=OTHER_USER_ID)
    holidays = await get_holidays(session, OTHER_USER_ID)
    holiday_id = holidays[0].id

    await delete_holiday(session, OTHER_USER_ID, holiday_id)

    after = await get_holidays(session, OTHER_USER_ID)
    assert len(after) == 1

