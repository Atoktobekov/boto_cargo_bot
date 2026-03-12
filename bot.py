import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command

from config import BOT_TOKEN, ADMIN_IDS
from parser import parse_excel
from database import get_by_track, get_by_code


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):

    await message.answer(
        "📦 Бот отслеживания посылок\n\n"
        "Используйте команду:\n"
        "/track КОД"
    )


@dp.message(Command("track"))
async def track(message: Message):

    args = message.text.split()

    if len(args) < 2:
        await message.answer("Введите код после команды.\nПример:\n/track BLT-0024")
        return

    code = args[1]

    # поиск по персональному коду
    if "-" in code:

        rows = get_by_code(code)

        if not rows:
            await message.answer("Посылки не найдены")
            return

        text = "📦 Ваши посылки\n\n"

        for r in rows:

            text += f"{r[0]}\n"
            text += f"Статус: {r[2]}\n"
            text += f"Дата: {r[3]}\n\n"

        await message.answer(text)

    else:

        r = get_by_track(code)

        if not r:
            await message.answer("Посылка не найдена")
            return

        text = (
            f"📦 Посылка\n\n"
            f"Трек: {r[0]}\n"
            f"Статус: {r[2]}\n"
            f"Дата: {r[3]}"
        )

        await message.answer(text)


@dp.message(Command("upload"))
async def upload(message: Message):

    if message.from_user.id not in ADMIN_IDS:
        return

    await message.answer("Отправьте Excel файл")


@dp.message(F.document)
async def handle_file(message: Message):

    if message.from_user.id not in ADMIN_IDS:
        return

    file = await bot.get_file(message.document.file_id)

    path = file.file_path

    downloaded = await bot.download_file(path)

    filename = message.document.file_name

    with open(filename, "wb") as f:
        f.write(downloaded.read())

    count = parse_excel(filename, filename)

    await message.answer(f"Файл обработан\nСтрок: {count}")


async def main():
    print("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())