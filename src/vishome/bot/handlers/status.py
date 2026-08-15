from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup
from aiogram import F

router = Router()

@router.message(CommandStart())

async def start(message: Message) -> None:
    kb = [
        [
            KeyboardButton(text = "System status")
        ]
    ]
    keyboard = ReplyKeyboardMarkup(
        keyboard=kb,
        resize_keyboard=True
    )
    await message.answer("Welcome to the VisBot!", reply_markup=keyboard)

@router.message(Command("status"))
async def status(message: Message) -> None:
    await message.answer("stub")

@router.message(F.text == "System status")
async def stub(message: Message) -> None:
    await message.answer("stub but with button")