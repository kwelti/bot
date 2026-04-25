import asyncio

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = "8373696022:AAH0SS1M-fM_fmI_GqC1THf2EQmer3nvIjw"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Привіт! Як ти, давай поспілкуємось!")




# --- ОБРОБНИКИ КОМАНД ---
@dp.message(F.text)

async def handle_text_message(message: Message):
    """
    Відповідає на будь-яке текстове повідомлення, повторюючи його.
    Цей обробник є загальним і спрацює, якщо попередні (команди) не спрацювали.
    """
    user_text = message.text.lower() # Переводимо в нижній регістр для зручності порівняння

    if "привіт" in user_text or "добрий день" in user_text:
        await message.answer("Привіт! Чим можу допомогти?")
    elif "як справи" in user_text:
        await message.answer("У мене все чудово, працюю над вашими запитами!")
    elif "дякую" in user_text or "спасибі" in user_text:
        await message.answer("Завжди радий допомогти!")
    else:
        @dp.message()
        async def echo_handler(message: Message):
            await message.answer(message.text + "шпгшгнп")

async def main():
    """
    Головна функція для запуску бота.
    """
    # Включаємо наш роутер до диспетчера

    # Запускаємо процес отримання оновлень (polling)
    # Зверніть увагу: всі необроблені оновлення будуть пропущені під час запуску
    await dp.start_polling(bot, skip_update=True)


if __name__ == "__main__":
    print("Бот запускається...")
    asyncio.run(main())
    print("Бот зупинено.")