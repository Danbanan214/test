import logging
import asyncio
import base64
import sqlite3

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    Message,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    CallbackQuery,
    BufferedInputFile,
)
from aiogram.fsm.state import State, StatesGroup

from Config import BOT_TOKEN

dp = Dispatcher()

def get_records():
    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute("SELECT id, film FROM films")
    records = cursor.fetchall()

    conn.close()
    return records

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(f"Hello, {message.from_user.full_name}")


@dp.message(CommandStart())
async def start(message: Message):
    logger.info(f"User {message.from_user.id} запустив бота")
    await message.answer(f"Hello, {message.from_user.full_name}")


@dp.message(CommandStart())
async def start(message: Message):
    logger.info(f"User {message.from_user.id} запустив бота")
    await message.answer(f"Hello, {message.from_user.full_name}")


@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer("напиши /cars")


@dp.message(Command("cars"))
async def show_films(message: Message):
    records = get_records()

    keyboard = [
        [InlineKeyboardButton(text=name, callback_data=f"record_{record_id}")]
        for record_id, name in records
    ]

    reply_markup = InlineKeyboardMarkup(inline_keyboard=keyboard)
    await message.answer("Choose a car:", reply_markup=reply_markup)


@dp.callback_query(lambda c: c.data.startswith("record_"))
async def record_button(callback: CallbackQuery):
    await callback.answer()

    film_id = int(callback.data.replace("record_", ""))

    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, film, opis, poster FROM films WHERE id = ?",
        (film_id,)
    )
    record = cursor.fetchone()

    conn.close()

    id, name, desc, poster = record

    if "," in poster:
        poster = poster.split(",")[1]

    image_bytes = base64.b64decode(poster)

    await callback.message.reply_photo(
        photo=BufferedInputFile(image_bytes, filename="poster.jpg"),
        caption=desc,
    )


class FilmForm(StatesGroup):
    name = State()
    description = State()
    poster = State()


class UpdateFilmForm(StatesGroup):
    film_id = State()
    name = State()
    description = State()
    poster = State()


class DeleteSelectedFilmForm(StatesGroup):
    name = State()
    accept = State()


@dp.message(Command("add_car"))
async def add_film(message: Message, state: FSMContext):
    await state.set_state(FilmForm.name)
    await message.answer("Enter name :")


@dp.message(FilmForm.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(FilmForm.description)
    await message.answer("Enter discription :")


@dp.message(FilmForm.description)
async def get_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await state.set_state(FilmForm.poster)
    await message.answer("Send photo:")


@dp.message(FilmForm.poster)
async def get_poster(message: Message, state: FSMContext):
    photo = message.photo[-1]

    file = await message.bot.get_file(photo.file_id)
    file_bytes = await message.bot.download_file(file.file_path)

    image_base64 = "data:image/jpeg;base64," + base64.b64encode(
        file_bytes.read()
    ).decode("utf-8")

    data = await state.get_data()

    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO films (film, opis, poster, user_id) VALUES (?, ?, ?, ?)",
        (data["name"], data["description"], image_base64, message.from_user.id),
    )

    conn.commit()
    conn.close()

    await state.clear()
    await message.answer("Done")


@dp.message(Command("update"))
async def update_film(message: Message, state: FSMContext):
    records = get_records()


    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=name, callback_data=f"update_{record_id}")]
            for record_id, name in records
        ]
    )

    await state.set_state(UpdateFilmForm.film_id)
    await message.answer("Select a car to edit:", reply_markup=keyboard)


@dp.callback_query(lambda c: c.data.startswith("update_"))
async def update_select(callback: CallbackQuery, state: FSMContext):
    film_id = int(callback.data.replace("update_", ""))

    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM films WHERE id = ? AND user_id = ?",
        (film_id, callback.from_user.id)
    )
    if not cursor.fetchone():
        await callback.message.answer("That is not urs")
        await callback.answer()
        conn.close()
        return

    conn.close()

    await state.update_data(film_id=film_id)
    await state.set_state(UpdateFilmForm.name)

    await callback.message.answer("Enter new name :")
@dp.message(Command("delete"))
async def delete_film(message: Message, state: FSMContext):
    records = get_records()

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=name, callback_data=f"delete_{record_id}")]
            for record_id, name in records
        ]
    )

    await message.answer("Select a listing", reply_markup=keyboard)
    await state.clear()


@dp.callback_query(lambda c: c.data.startswith("delete_"))
async def delete_select(callback: CallbackQuery, state: FSMContext):
    film_id = int(callback.data.replace("delete_", ""))

    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT film FROM films WHERE id = ? AND user_id = ?",
        (film_id, callback.from_user.id)
    )

    name = cursor.fetchone()[0]
    conn.close()

    await state.update_data(film_id=film_id)

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Yes", callback_data="confirm_delete"),
            InlineKeyboardButton(text="❌ No", callback_data="cancel_delete"),
        ]
    ])

    await callback.message.answer(f"Видалити фільм: {name}?", reply_markup=keyboard)
    await callback.answer()


@dp.callback_query(lambda c: c.data == "confirm_delete")
async def confirm_delete(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    film_id = data["film_id"]

    conn = sqlite3.connect("Films.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM films WHERE id = ? AND user_id = ?",
        (film_id, callback.from_user.id)
    )

    conn.commit()
    conn.close()

    await state.clear()
    await callback.message.answer(" ✅")
    await callback.answer()


@dp.callback_query(lambda c: c.data == "cancel_delete")
async def cancel_delete(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer(" ❌")
    await callback.answer()


async def main():
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())