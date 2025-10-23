from aiogram import Dispatcher
from .users import setup_users_routers


def setup_routers(dp: Dispatcher):
    # User handler'lari

    setup_users_routers(dp)
