from aiogram import Dispatcher
from .throttling import ThrottlingMiddleware


def setup_middlewares(dp: Dispatcher, throttle_time: float = 0.5):
    """
    Barcha middleware'larni ulash

    Args:
        dp: Dispatcher
        throttle_time: Throttling vaqti (soniyalarda)
    """
    # Throttling middleware - spam oldini olish
    dp.message.middleware(ThrottlingMiddleware(time_limit=throttle_time))

    # Bu yerga boshqa middleware'lar ham qo'shish mumkin:
    # dp.message.middleware(LoggingMiddleware())
    # dp.callback_query.middleware(SomeMiddleware())