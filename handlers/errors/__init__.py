from aiogram import Dispatcher
from . import error_handler


def setup_errors_routers(dp: Dispatcher):
    dp.include_router(error_handler.router)
