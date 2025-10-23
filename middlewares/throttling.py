from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message
from cachetools import TTLCache


class ThrottlingMiddleware(BaseMiddleware):
    """
    Throttling middleware - foydalanuvchilarning spam yuborishini oldini olish
    """
    def __init__(self, time_limit: float = 0.5):
        """
        Args:
            time_limit: Xabarlar orasidagi minimal vaqt (soniyalarda)
        """
        self.cache = TTLCache(maxsize=10_000, ttl=time_limit)

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        """Middleware asosiy funksiyasi"""
        user_id = event.from_user.id

        # Agar foydalanuvchi cache'da bo'lsa
        if user_id in self.cache:
            # Foydalanuvchi tilini aniqlash
            user_lang = event.from_user.language_code or "uz"

            # Lokalizatsiya
            translations = {
                "uz": "⚠️ So'rovlar soni juda ko'p! Iltimos, biroz kuting.",
                "en": "⚠️ Too many requests! Please wait a bit.",
                "ru": "⚠️ Слишком много запросов! Пожалуйста, подождите."
            }
            text = translations.get(user_lang, translations["en"])

            await event.answer(text)
            return

        # Foydalanuvchini cache'ga qo'shish
        self.cache[user_id] = True

        # Handler'ni davom ettirish
        return await handler(event, data)