import logging
from aiogram import Bot, Dispatcher, executor, types
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def start_cmd(message: types.Message):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton(
        "🛍 Відкрити магазин",
        web_app=types.WebAppInfo(url="https://YOUR_WEBAPP_URL")
    ))
    await message.answer("Привіт! Це мій магазин 👇", reply_markup=kb)

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
