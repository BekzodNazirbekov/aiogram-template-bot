import logging
from aiogram import Router
from aiogram.types import ErrorEvent
from aiogram.exceptions import (
    TelegramBadRequest,
    TelegramNotFound,
    TelegramConflictError,
    TelegramUnauthorizedError,
    TelegramForbiddenError,
    TelegramAPIError
)

router = Router()
logger = logging.getLogger(__name__)


@router.error()
async def error_handler(event: ErrorEvent):
    """
    Global xatoliklar handler'i
    """
    logger.error(f"Error: {event.exception}", exc_info=True)

    update = event.update
    exception = event.exception

    try:
        # Bad Request xatoliklari
        if isinstance(exception, TelegramBadRequest):
            if "message is not modified" in str(exception).lower():
                logger.warning("Message not modified")
                return True

            elif "message to delete not found" in str(exception).lower():
                logger.warning("Message to delete not found")
                return True

            elif "message can't be deleted" in str(exception).lower():
                logger.warning("Message can't be deleted")
                return True

            elif "query is too old" in str(exception).lower():
                logger.warning("Callback query is too old")
                return True

            elif "message text is empty" in str(exception).lower():
                logger.warning("Message text is empty")
                return True

            else:
                logger.error(f"TelegramBadRequest: {exception}")
                if update.message:
                    await update.message.answer(
                        "❌ Xatolik yuz berdi. Iltimos qaytadan urinib ko'ring."
                    )

        # Not Found xatoliklari
        elif isinstance(exception, TelegramNotFound):
            logger.error(f"TelegramNotFound: {exception}")
            return True

        # Conflict xatoliklari
        elif isinstance(exception, TelegramConflictError):
            logger.error(f"TelegramConflictError: {exception}")
            return True

        # Unauthorized xatoliklari
        elif isinstance(exception, TelegramUnauthorizedError):
            logger.error(f"TelegramUnauthorizedError: {exception}")
            return True

        # Forbidden xatoliklari (bot bloklangan)
        elif isinstance(exception, TelegramForbiddenError):
            logger.error(f"TelegramForbiddenError: Bot blocked by user")
            return True

        # Boshqa Telegram API xatoliklari
        elif isinstance(exception, TelegramAPIError):
            logger.error(f"TelegramAPIError: {exception}")
            if update.message:
                await update.message.answer(
                    "❌ Telegram API xatolik. Iltimos keyinroq urinib ko'ring."
                )
            return True

        # Boshqa barcha xatoliklar
        else:
            logger.critical(f"Unexpected error: {exception}", exc_info=True)
            if update.message:
                await update.message.answer(
                    "❌ Kutilmagan xatolik yuz berdi."
                )
            return True

    except Exception as e:
        logger.critical(f"Error in error handler: {e}", exc_info=True)
        return True