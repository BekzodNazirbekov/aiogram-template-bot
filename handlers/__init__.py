from aiogram import Dispatcher

from .errors import setup_errors_routers
from .users import setup_users_routers


def setup_routers(dp: Dispatcher):
    # Error handler'lari
    setup_errors_routers(dp)

    # User handler'lari
    setup_users_routers(dp)
