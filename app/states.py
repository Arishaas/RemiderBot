from aiogram.fsm.state import StatesGroup, State


class AddHoliday(StatesGroup):
    name = State()
    date = State()
    time = State()
    text = State()
