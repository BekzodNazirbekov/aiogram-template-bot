import asyncio
import logging
import sys

from aiogram import Router

from middlewares import setup_middlewares
from loader import dp, bot
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands

# Router yaratish
router = Router()

# middleware-ni qo‘shish
setup_middlewares(router)


async def main() -> None:
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    await on_startup_notify(bot)
    await set_default_commands(bot)
    await dp.start_polling(bot)
    await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Shutting down")
