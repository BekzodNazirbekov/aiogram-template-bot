from aiogram import Dispatcher
from . import start
from . import help
from . import echo

def setup_users_routers(dp: Dispatcher):
    dp.include_router(start.router)
    dp.include_router(help.router)
    dp.include_router(echo.router)
