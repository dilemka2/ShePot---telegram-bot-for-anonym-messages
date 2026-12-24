import asyncio

from aiogram import Bot, Dispatcher, F

from config import BOT_TOKEN
from handlers import routers


async def main():
    dp = Dispatcher()
    dp.message.filter(F.chat.type == "private")
    dp.include_routers(*routers)
    await dp.start_polling(Bot(BOT_TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
