
import os
import asyncio

from aiogram import Dispatcher, Bot

from dotenv import load_dotenv

from routes.routes import router

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
provider_token = os.getenv("PAYMENT_PROVIDER_TOKEN")
# provider_token = os.getenv("PAYMENT_PROVIDER_TOKEN")

dp = Dispatcher()

dp.include_router(router)


async def main():
    if not TOKEN:
        print("Xatolik: BOT_TOKEN topilmadi! .env fayilni tekshiring. ")
        return
        
    bot = Bot(token=TOKEN)
    
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
    
    print("bot started Ishlaypati")
    
    
    # await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print('Bot stopped!')