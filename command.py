import os
import asyncio
import re


from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext # Імпорт FSMContext
from aiogram.fsm.state import State, StatesGroup # Імпорт State та StatesGroup
from aiogram.exceptions import TelegramAPIError


BOT_TOKEN = ("8373696022:AAH0SS1M-fM_fmI_GqC1THf2EQmer3nvIjw")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
router = Router()


class CountingStates(StatesGroup):
    """
    Клас, що визначає стани для процесу реєстрації користувача.
    """
    number_1 = State()
    number_2 = State()
    action = State()



@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привіт, {message.from_user.first_name}! Я бот, який демонструє FSM.\n"
        "Щоб щось порахувати, введи команду /count."
    )

@router.message(Command("count"))
async def cmd_count(message: Message, state: FSMContext):
    """
    Починає процес задання цифр, переводить бота у перший стан (name).
    """
    await message.answer("Привіт! \nБудь ласка, введіть перше число")
    await state.set_state(CountingStates.number_1) # Встановлюємо стан "number_1"

@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext):
    """
    Дозволяє користувачеві скасувати поточний процес FSM у будь-який момент.
    """
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Вже немає активних операцій для скасування.")
        return

    await state.clear() # Очищаємо всі дані стану
    await message.answer("Операцію скасовано. Можете почати знову, якщо потрібно.",
        reply_markup=None)
        

# --- ОБРОБНИКИ ДЛЯ КОЖНОГО СТАНУ ---

@router.message(CountingStates.number_1)
async def number_2(message: Message, state: FSMContext):
    """
    Обробляє ім'я, введене користувачем, зберігає його та переходить до запиту email.
    """


    await state.update_data(number_1=message.text)
    await message.answer("Дякую! Тепер введіть друге число")
    await state.set_state(CountingStates.number_2)# Переходимо до стану "email"

@router.message(CountingStates.number_2)
async def name_2(message: Message, state: FSMContext):

    await state.set_state(CountingStates.action) # Переходимо до стану "age"
    await message.answer("Дякую! Тепер введіть дію.")
    await state.update_data(action=message.text)

@router.message(CountingStates.action)
async def process_action(message: Message, state: FSMContext):
    """
    Обробляє вік, виконує валідацію, зберігає та завершує процес реєстрації.
    """




    await state.update_data(action=message.text)
    user_data = await state.get_data()
    action = user_data.get('action')
    number_1 = user_data.get('number_1')
    number_2 = user_data.get('number_2')




    if action == "+":
        await message.answer(number_1 + number_2 )
    elif action == "*":
        await message.answer(number_1 * number_2 )
    elif action == "/":
        await message.answer(number_1 / number_2)
    elif action == "-":
        await message.answer(number_1 - number_2 )
    else:
        await message.answer("Введіть дію для числел")






    await message.answer(
        f"Реєстрація завершена! Ваші дані:\n"
        f"Перше число: {user_data.get('name')}\n"
        f"Друге число: {user_data.get('email')}\n"
        f"Дія {user_data.get('age')}"
    )
    await state.clear() # Очищаємо стан, завершуючи FSM

# --- ЗАПУСК БОТА ---
async def main():
    dp.include_router(router) # Додаємо FSM-роутер до диспетчера
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("Бот для керування станом запускається...")
    asyncio.run(main())
    print("Бот зупинено.")
