from aiogram import types, Router
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from sqlalchemy.ext.asyncio import AsyncSession

from app.repo import add_holidays, get_holidays, delete_holiday
from app.keyboards import main_kb, BTN_ADD, BTN_DELETE, BTN_CANCEL, BTN_LIST
from config import PAPA_ID
from app.states import AddHoliday
from app.validators import is_valid_time, is_valid_date

router = Router()


@router.message(Command("start"))
async def start(msg: types.Message):
    if msg.from_user.id == PAPA_ID:
        await msg.answer(
            "Приветик, папа!❤️\n\n"
            "Этот бот для тебя🤖\n"
            "В нем уже хранятся самые важные праздники\n"
            "Но если ты хочешь еще что-то добавить - дерзай",
            reply_markup=main_kb
        )
    else:
        await msg.answer(
            "Привет👋🏻\n\n"
            "Я помогу тебе не забывать важные даты📅🖊\n\n"
            "Что я умею:\n"
            "-Напоминать о важных для тебя датах 📋\n"
            "-Ты можешь добавить свои даты ➕\n"
            "-А так же можно в любой момент удалить даты, если они уже не актуальны\n\n"
            "Чтобы совершить какое-то действие - просто нажми на нужную кнопку 😊",
            reply_markup=main_kb
        )


@router.message(lambda m: m.text == BTN_LIST)
async def list_holidays(msg: types.Message, session: AsyncSession):
    holidays = await get_holidays(session, msg.from_user.id)

    if not holidays:
        await msg.answer("У тебя пока нет отмеченных праздников! 🥲\n\n Добавь их и мы начнем работу")
        return

    text = "Твои праздники\n\n"

    for h in holidays:
        text += f"🎉 [{h.id}] {h.name}\n"
        text += f"📅 {h.date} 🕐 {h.time}\n\n"

    await msg.answer(text)


@router.message(lambda m: m.text == BTN_ADD)
async def add_help(msg: types.Message, state: FSMContext):
    await state.set_state(AddHoliday.name)
    await msg.answer("🖊 Введи название праздника")


@router.message(AddHoliday.name)
async def add_name(msg: types.Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await state.set_state(AddHoliday.date)
    await msg.answer("📅 Введи дату (например: 22.06)")


@router.message(AddHoliday.date)
async def add_date(msg: types.Message, state: FSMContext):
    if not is_valid_date(msg.text):
        await msg.answer("Формат даты неверный. Введи в формате ДД.ММ, например, 22.12")
        return
    await state.update_data(date=msg.text)
    await state.set_state(AddHoliday.time)
    await msg.answer("🕓 Введи время (например: 10:00)")


@router.message(AddHoliday.time)
async def add_time(msg: types.Message, state: FSMContext):
    if not is_valid_time(msg.text):
        await msg.answer("Неверный формат времени. Введи в формате ЧЧ:ММ, например, 15:10")
        return
    await state.update_data(time=msg.text)
    await state.set_state(AddHoliday.text)
    await msg.answer("📎 Введи текст напоминания")


@router.message(AddHoliday.text)
async def add_text(msg: types.Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()

    await add_holidays(
        session,
        user_id=msg.from_user.id,
        name=data["name"],
        date=data["date"],
        time=data["time"],
        message=msg.text,
    )

    await msg.answer(
        "🎉 Праздник добавлен\n\n"
        f"{data['name']}\n"
        f"{data['date']} {data['time']}"
    )

    await state.clear()


@router.message(lambda m: m.text == BTN_CANCEL)
async def cancel(msg: types.Message, state: FSMContext):
    await state.clear()
    await msg.answer("Действие отменено‼️")


@router.message(lambda m: m.text == BTN_DELETE)
async def delete_help(msg: types.Message):
    await msg.answer(
        "Отправь ID праздника, чтобы удалить его.\n"
        "ID виден в списке праздников"
    )


@router.message(lambda m: m.text and m.text.isdigit())
async def delete(msg: types.Message, session: AsyncSession):
    holiday_id = int(msg.text)
    await delete_holiday(session, msg.from_user.id, holiday_id)
    await msg.answer(
        f"Праздник с ID {holiday_id} удален"
    )


@router.message()
async def fallback(msg: types.Message):
    await msg.answer(
        "К сожалению, я не понимаю твою команду, попробуй кнопки🥺",
        reply_markup=main_kb,
    )
