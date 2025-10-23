from aiogram import Router
from .throttling import setup_throttling


def setup_middlewares(router: Router):
    setup_throttling(router)
