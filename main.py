
import os,asyncio

from aiogram import Dispatcher, Bot

from dotenv import load_dotenv

from routes.routes import router

load_dotenv()

TOKEN = os.getenv("BOT_TOKENT")


dp = Dispatcher()

dp.include_router(router)


async def main():
    if not TOKEN:
        print("Xatolik: BOT_TOKEN topilmadi! .env fayilni tekshiring. ")
        return
    
    print("bot started Ishlaypati")
    
    bot = Bot(token=TOKEN)
    
    await dp.start_polling(bot)

if __name__ == "__main__":
    
    asyncio.run(main())
    