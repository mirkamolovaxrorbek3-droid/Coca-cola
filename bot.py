from aiogram import Bot, Dispatcher, types, F
from aiogram.types import WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
import asyncio

TOKEN = "8558360172:AAGlsV7H3ofODIUawLjaOA30u4iqCK3bhCA"  # o'zingizning token

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(commands="start")
async def start_cmd(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🎄 Coca‑Cola Yangi yil aksiyasi",
                web_app=WebAppInfo(url="https://YOUR_GITHUB_PAGES_URL/index.html")
            )
        ]
    ])
    await message.answer(
        "🎁 Mini‑appga kirish uchun tugmani bosing!",
        reply_markup=keyboard
    )

@dp.message(F.web_app_data)
async def web_app_handler(message: types.Message):
    data = message.web_app_data.data
    await message.answer(f"Mini‑appdan kelgan ma'lumot: {data}")

if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
