import asyncio
import logging

import betterlogging
from loader import dp, bot
from handlers import setup_routers
from middlewares import setup_middlewares
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands


async def main() -> None:
    betterlogging.basic_colorized_config(level=logging.INFO)

    # Middleware'larni ulash (throttling va boshqalar)
    setup_middlewares(dp, throttle_time=0.5)

    # Router'larni ro'yxatdan o'tkazish
    setup_routers(dp)

    # Webhook o'chirish
    await bot.delete_webhook(drop_pending_updates=True)

    # Adminlarga xabar
    await on_startup_notify(bot)

    # Bot komandalarini o'rnatish
    await set_default_commands(bot)

    # Polling boshlash
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")
