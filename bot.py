import logging
import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiohttp import TCPConnector

logging.basicConfig(level=logging.INFO)

TOKEN =os.getenv("TOKEN")


# --- Асинхронная функция запуска ---
async def main():
    # Создаем бот без прокси
    bot = Bot(token=TOKEN)
    dp = Dispatcher()



    translit_table = {
        "А":"A", "Б":"B", "В":"V", "Г":"G", "Д":"D", "Е":"E", "Ё":"E", "Ж":"ZH",
        "З":"Z", "И":"I", "Й":"I", "К":"K", "Л":"L", "М":"M", "Н":"N", "О":"O",
        "П":"P", "Р":"R", "С":"S", "Т":"T", "У":"U", "Ф":"F", "Х":"KH", "Ц":"TS",
        "Ч":"CH", "Ш":"SH", "Щ":"SHCH", "Ъ":"", "Ы":"Y", "Ь":"", "Э":"E", "Ю":"IU", "Я":"IA",
        "а":"a", "б":"b", "в":"v", "г":"g", "д":"d", "е":"e", "ё":"e", "ж":"zh",
        "з":"z", "и":"i", "й":"i", "к":"k", "л":"l", "м":"m", "н":"n", "о":"o",
        "п":"p", "р":"r", "с":"s", "т":"t", "у":"u", "ф":"f", "х":"kh", "ц":"ts",
        "ч":"ch", "ш":"sh", "щ":"shch", "ъ":"", "ы":"y", "ь":"", "э":"e", "ю":"iu", "я":"ia"
    }

    def transliterate(name: str) -> str:
        result = "".join(translit_table.get(letter, letter) for letter in name)
        return " ".join(word.capitalize() for word in result.split())

    @dp.message(Command(commands=["start"]))
    async def start_command(message: types.Message):
        user_name = message.from_user.full_name
        user_id = message.from_user.id
        text = f"Привет, {user_name}! Введите своё ФИО для транслитерации по приказу МИД России №2113."
        logging.info(f"{user_name} ({user_id}) запустил бота")
        await bot.send_message(chat_id=user_id, text=text)

    @dp.message()
    async def handle_text(message: types.Message):
        user_name = message.from_user.full_name
        user_id = message.from_user.id
        text = (message.text or "").strip()
        logging.info(f"{user_name} ({user_id}): {text}")

        if not text:
            await message.reply("Пожалуйста, введите ФИО.")
            return

        if len(text.split()) >= 2:
            translit = transliterate(text)
            await message.answer(f"Транслитерация: {translit}")
        else:
            await message.answer("Пожалуйста введите ФИО через пробел")

    logging.info("Бот запущен и готов к работе")
    await dp.start_polling(bot)

# --- Точка входа ---
if __name__ == "__main__":
    asyncio.run(main())