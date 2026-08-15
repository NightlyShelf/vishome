import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from src.vishome.bot.handlers import get_routers

async def main():
    load_dotenv()
    token = getenv("BOT_TOKEN")
    if not token:
        error = "No token provided"
        raise ValueError(error)
    bot = Bot(token=token)
    dp = Dispatcher()
    dp.include_router(*get_routers())

    print("Starting bot...")
    try:
        await dp.start_polling(bot)
    finally:
        print("bot stopped")


if __name__ == '__main__':
    asyncio.run(main())