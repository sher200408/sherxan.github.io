
import os

from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import (
    Message,
    LabeledPrice,
    PreCheckoutQuery
)

from keyboard.keyboards import keyboard

router = Router()


PRICE = {
    '1': [LabeledPrice(label='Item1', amount=100000)],
    '2': [LabeledPrice(label='Item2', amount=200000)],
    '3': [LabeledPrice(label='Item3', amount=300000)],
    '4': [LabeledPrice(label='Item4', amount=400000)],
    '5': [LabeledPrice(label='Item5', amount=500000)],
    '6': [LabeledPrice(label='Item6', amount=600000)]
}


@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        'Тестируем WebApp!',
        reply_markup=keyboard
    )


@router.message(F.web_app_data)
async def buy_process(message: Message, bot: Bot):
    
    
    provider_token = os.getenv("PAYMENT_PROVIDER_TOKEN")

    item_id = message.web_app_data.data

    print("WebApp data:", item_id)

    if item_id not in PRICE:
        await message.answer("Mahsulot topilmadi!")
        return

    if not provider_token:
        await message.answer("Payment provider token topilmadi!")
        return

    await bot.send_invoice(
        chat_id=message.chat.id,
        title='Laptop',
        description='Description',
        provider_token=provider_token,
        currency='UZS',
        need_email=True,
        prices=PRICE[item_id],
        start_parameter='example',
        payload=f'item_{item_id}'
    )


@router.pre_checkout_query()
async def pre_checkout_process(query: PreCheckoutQuery, bot: Bot):

    await bot.answer_pre_checkout_query(
        query.id,
        ok=True
    )


@router.message(F.successful_payment)
async def successful_payment(message: Message):

    payment = message.successful_payment

    await message.answer(
        f'Платеж прошел успешно!\n'
        f'Summa: {payment.total_amount}\n'
        f'Valyuta: {payment.currency}'
    )
