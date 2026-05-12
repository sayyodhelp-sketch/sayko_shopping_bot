
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from config import BOT_TOKEN, ADMIN_ID

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🛍 Mahsulotlar")],
        [KeyboardButton(text="🛒 Savatcha")],
        [KeyboardButton(text="📦 Buyurtmalarim")],
        [KeyboardButton(text="☎ Aloqa")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start(message: Message):
    text = (
        "Assalomu alaykum! Sayko Shopping botiga xush kelibsiz.\n\n"
        "Добро пожаловать в Sayko Shopping!"
    )
    await message.answer(text, reply_markup=main_menu)

@dp.message(F.text == "🛍 Mahsulotlar")
async def products(message: Message):
    await message.answer(
        "👕 Mahsulotlar tez orada qo'shiladi.\n"
        "👕 Товары скоро будут добавлены."
    )

@dp.message(F.text == "☎ Aloqa")
async def contact(message: Message):
    await message.answer(
        "Admin bilan bog'lanish: @sayko_admin"
    )

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
