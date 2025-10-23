from aiogram import Router, types
from time import time


class ThrottlingMiddleware:
    """
    Simple middleware for rate limiting messages
    """

    def __init__(self, limit: float = 0.5, key_prefix: str = "antiflood_"):
        self.rate_limit = limit
        self.prefix = key_prefix
        self.last_request = {}  # Foydalanuvchi so'rovlarini saqlash uchun

    async def __call__(self, handler, event: types.Message, data: dict):
        # Handler ma'lumotlarini olish (handler_func.__name__ o'rniga umumiy kalit)
        handler_func = data.get("handler")
        if handler_func:
            limit = getattr(handler_func, "throttling_rate_limit", self.rate_limit)
            # __name__ o'rniga unique kalit sifatida handler ID yoki default qiymat
            key = getattr(handler_func, "throttling_key", f"{self.prefix}_handler")
        else:
            limit = self.rate_limit
            key = f"{self.prefix}_message"

        # Foydalanuvchi ID si bilan kalit yaratish
        user_key = f"{key}_{event.from_user.id}"
        current_time = time()

        # Throttling logikasi
        if user_key in self.last_request:
            last_time = self.last_request[user_key]
            if current_time - last_time < limit:
                await self.message_throttled(event)
                return
        self.last_request[user_key] = current_time

        return await handler(event, data)

    async def message_throttled(self, message: types.Message):
        # Foydalanuvchi tilini aniqlash (standart: uz)
        user_lang = message.from_user.language_code or "uz"
        # Oddiy lokalizatsiya so'zlari
        translations = {
            "uz": "So‘rovlar soni juda ko‘p! Iltimos, biroz kuting.",
            "en": "Too many requests! Please wait a bit.",
            "ru": "Слишком много запросов! Пожалуйста, подождите."
        }
        text = translations.get(user_lang, translations["en"])  # Agar til topilmasa, en ishlatiladi
        await message.answer(text)


# Middleware-ni ro‘yxatdan o‘tkazish uchun
def setup_throttling(router: Router, limit: float = 0.5):
    throttling_middleware = ThrottlingMiddleware(limit=limit)
    router.message.middleware(throttling_middleware)
