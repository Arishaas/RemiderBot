from aiogram import types
from bot import dp
from data_base import add_holiday, get_holidays, delete_holiday
from config import PAPA_ID
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from states import AddHoliday
from aiogram.fsm.context import FSMContext


main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Список")],
        [KeyboardButton(text="Добавить событие")],
        [KeyboardButton(text="Удалить событие")],
        [KeyboardButton(text="Отмена")]
    ],
    resize_keyboard=True
)





@dp.message(commands=["start"])
async def start(msg: types.Message):
    if msg.from_user.id == PAPA_ID:
        await msg.answer(
            "Приветик, папа!\n\n"
            "Этот бот для тебя\n"
            "В нем уже хранятся самые важные праздники\n"
            "Но если ты хочешь еще что-то добавить - дерзай",
            reply=main_kb
        )
        return
    else:
        await msg.answer(
            "Привет\n\n"
            "Я помогу тебе не забывать важные даты\n\n"
            "Что я умею:\n"
            "-Напоминать о важных для тебя датах\n"
            "-Ты можешь добавить свои даты\n"
            "-А так же можно в любой момент удалить даты, если они уже не актуальны\n\n"
            "Чтобы добавить праздник\n"
            "Напиши мне сообщение в формате:\n"
            "Название| Дата | Время| Текст\n\n"
            "Чтобы посмотреть список - напиши мне: список\n"
            "Чтобы уалить заметку - отправь ID события",
            reply=main_kb
        )


@dp.message(lambda m: m.text == "Список")
async def list_holidays(msg: types.Message):
    holidays = await get_holidays(msg.from_user.id)

    if not holidays:
        await msg.answer("У тебя пока нет отмеченных праздников!\n\n Добавь их и мы начнем работу")
        return

    text = "Твои праздники\n\n"

    for h in holidays:
        text += f"{h[0]}\n {h[1]}\n {h[2]}\n {h[3]}\n\n"

    await msg.answer(text)


@dp.message(lambda m: m.text == "Добавить")
async def add_help(msg: types.Message, state: FSMContext):
    await state.set_state(AddHoliday.name)

    await msg.answer("Введи название праздника")


@dp.message(AddHoliday.name)
async def add_name(msg: types.Message, state: FSMContext):
    await state.update_data(name=msg.text)

    await state.set_state(AddHoliday.date)
    await msg.answer("Введи дату (например: 22.06)")


@dp.message(AddHoliday.date)
async def add_data(msg: types.Message, state: FSMContext):
    await state.update_data(name=msg.text)

    await state.set_state(AddHoliday.time)
    await msg.answer("Введи время (например: 10:00)")


@dp.message(AddHoliday.time)
async def add_time(msg: types.Message, state: FSMContext):
    await state.update_data(name=msg.text)

    await state.set_state(AddHoliday.text)
    await msg.answer("Введи текст напоминания")


@dp.message(AddHoliday.text)
async def add_text(msg: types.Message, state: FSMContext):
    data = await state.get_data()

    await add_holiday(
        msg.from_user.id,
        data['name'],
        data['date'],
        data['time'],
        msg.text
    )

    await msg.answer(
        "Праздник добавлен\n\n"
        f"{data['name']}\n"
        f"{data['date']} {data['time']}"
    )

    await state.clear()


@dp.message(lambda m: m.text == "Отмена")
async def cancel(msg: types.Message, state: FSMContext):
    await state.clear()
    await msg.answer("Действие отменено")


@dp.message(lambda m: m.text == "Удалить")
async def delete_help(msg: types.Message):
    await msg.answer(
        "Отправь ID праздника, чтобы удалить его"
    )


@dp.message(lambda m: m.text.isdigit())
async def delete(msg: types.Message):
    holiday_id = int(msg.text)

    await delete_holiday(msg.from_user.id, holiday_id)

    await msg.answer(
        f"Праздник с ID {holiday_id} удален"
    )


@dp.message()
async def fallback(msg: types.Message):
    await msg.answer(
        "К сожалению, я не понимаю твою команду, попробуй кнопки",
        reply_markup=main_kb
    )
