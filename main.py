import asyncio
import logging
import sys

from aiogram import Router

import handlers
from handlers import setup_routers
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
    # Router'larni ro'yxatdan o'tkazish
    setup_routers(dp)
    await bot.delete_webhook()
    await on_startup_notify(bot)
    await set_default_commands(bot)
    await dp.start_polling(bot)

    await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Shutting down")
