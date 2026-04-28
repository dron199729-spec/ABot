import asyncio
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "7687076768:AAGhTC6ClAH6BxOlRHTaFaOPA076eApiGqU"
MANAGER_CHAT_ID = -1003942046505

bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📞 Оставить контакт", request_contact=True)]
    ],
    resize_keyboard=True
)

@router.message(F.text == "/start")
async def start(message: Message):
    await message.answer(
        "⚡️ Нажми кнопку и отправь контакт",
        reply_markup=keyboard
    )

@router.message(F.contact)
async def contact_handler(message: Message):
    c = message.contact

    text = (
        f"📥 НОВАЯ ЗАЯВКА\n\n"
        f"👤 Имя: {c.first_name}\n"
        f"📞 Телефон: {c.phone_number}\n"
        f"🆔 ID: {message.from_user.id}"
    )

    await bot.send_message(MANAGER_CHAT_ID, text)

    await message.answer("✅ Заявка отправлена менеджеру")

dp.include_router(router)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())