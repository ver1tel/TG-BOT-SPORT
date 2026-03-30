import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

API_TOKEN = "8762997319:AAFOM0R0CpXUimKE8tc2pS9k7mqA9zyZYoM"
logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

users = {}

cities = [
    "Москва", "Санкт-Петербург", "Казань", "Новосибирск",
    "Екатеринбург", "Нижний Новгород", "Самара",
    "Краснодар", "Ростов-на-Дону", "Челябинск",
    "Уфа", "Пермь"
]

sports = ["Баскетбол", "Волейбол", "Футбол", "Теннис", "Хоккей"]


def city_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=city)] for city in cities],
        resize_keyboard=True
    )


def sport_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=sport)] for sport in sports],
        resize_keyboard=True
    )


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я помогу найти людей для совместного спорта 🏀⚽\n\n"
        "Сначала выбери свой город 👇",
        reply_markup=city_keyboard()
    )


@dp.message()
async def handler(message: types.Message):
    user_id = message.from_user.id
    text = message.text

    # Выбор города
    if text in cities:
        users[user_id] = {
            "city": text,
            "sport": None,
            "username": message.from_user.username
        }

        await message.answer(
            f"📍 Город выбран: {text}\n\nТеперь выбери спорт 👇",
            reply_markup=sport_keyboard()
        )

    # Выбор спорта
    elif text in sports:
        user = users.get(user_id)

        if not user:
            await message.answer("⚠️ Сначала нажми /start")
            return

        user["sport"] = text

        matches = []
        for uid, u in users.items():
            if (
                uid != user_id and
                u["city"] == user["city"] and
                u["sport"] == user["sport"]
            ):
                if u["username"]:
                    matches.append(f"@{u['username']}")

        if matches:
            await message.answer(
                f"🎉 Найдены игроки для {text} в {user['city']}:\n\n" +
                "\n".join(matches)
            )
        else:
            await message.answer(
                f"😢 Пока нет игроков для {text} в {user['city']}\n"
                "Попробуй позже!"
            )

    else:
        await message.answer("👇 Пожалуйста, выбирай кнопками")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())