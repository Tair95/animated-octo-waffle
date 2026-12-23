import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from calculator import ProductCalculator

token = "YOUR_BOT_TOKEN"
bot = Bot(token=token)
dp = Dispatcher()

# Создаём клавиатуру с 3 кнопками внизу экрана
menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📊 Посчитать прибыль")],
        [KeyboardButton(text="🎨 Заказать инфографику"), KeyboardButton(text="📖 Инструкция")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Привет! Я калькулятор прибыли для WB и Ozon.\n"
        "Выбери действие в меню ниже или сразу отправь данные товара:\n"
        "Название Закупка Продажа Расходы\n\n"
        "Пример: Чехол 200 800 350",
        reply_markup=menu_keyboard
    )

@dp.message(F.text == "📊 Посчитать прибыль")
async def btn_calc(message: Message):
    await message.answer(
        "Отправь название товара (одним словом) и 3 числа через пробел:\n"
        "Закупка | Цена продажи | Все расходы (комиссия, логистика, налог)\n\n"
        "Пример: Наушники 400 1500 550"
    )

@dp.message(F.text == "🎨 Заказать инфографику")
async def btn_design(message: Message):
    await message.answer(
        "🎨 Создаю продающую инфографику и карточки товаров для WB, Ozon и Яндекс Маркета!\n\n"
        "✔ Выделю товар среди конкурентов и повышу CTR обложки\n"
        "✔ 2 варианта главного слайда на выбор + до 3 кругов правок\n"
        "✔ Срок: 1–2 дня\n"
        "✔ Цена: от 400 ₽ за слайд\n\n"
        "Напишите мне в личку для обсуждения заказа: @tair_design_wb95"
    )

@dp.message(F.text == "📖 Инструкция")
async def btn_help(message: Message):
    await message.answer(
        "📖 Как пользоваться ботом:\n"
        "Напиши одной строкой через пробел 4 параметра:\n"
        "1. Название товара (одним словом)\n"
        "2. Цена закупки (₽)\n"
        "3. Цена продажи на маркетплейсе (₽)\n"
        "4. Расходы на логистику, комиссию и налог (₽)\n\n"
        "Пример: Термос 500 1200 400"
    )

@dp.message()
async def calculate(message: Message):
    try:
        parts = message.text.split()
        name = parts[0]
        buy_price = int(parts[1])
        sell_price = int(parts[2])
        expenses = int(parts[3])

        item = ProductCalculator(name, buy_price, sell_price, expenses)
        await message.answer(item.get_report())
    except Exception:
        await message.answer(
            "❌ Неверный формат!\n"
            "Напиши название товара (одним словом) и 3 числа через пробел.\n"
            "Пример: Чехол 200 800 350"
        )

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
