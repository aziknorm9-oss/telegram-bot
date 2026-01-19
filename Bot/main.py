import asyncio
from aiogram import Bot, Dispatcher
from app.handlers import router
from config import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    try:
        print('bot is running...')
        dp.include_router(router)
        await dp.start_polling(bot)
    finally:
        print('bot stopped')
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())