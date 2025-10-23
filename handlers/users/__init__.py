from aiogram import Dispatcher
from . import start
from . import help


def setup_users_routers(dp: Dispatcher):
    dp.include_router(start.router)
    dp.include_router(help.router)
