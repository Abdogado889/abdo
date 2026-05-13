import logging

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.repositories.user_repo import UserRepository

logger = logging.getLogger(__name__)

router = Router(name="user_start")


@router.message(CommandStart())
async def cmd_start(message: Message, session: AsyncSession) -> None:
    """Handle /start command — register user and send welcome message."""
    user_repo = UserRepository(session)

    user, created = await user_repo.get_or_create(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
    )

    if created:
        logger.info(
            "New user registered: telegram_id=%d, name=%s",
            user.telegram_id,
            user.full_name,
        )
        await message.answer(
            f"Welcome, <b>{message.from_user.full_name}</b>! 🎉\n\n"
            "You have been registered successfully.\n"
            "Use the menu to browse our catalog."
        )
    else:
        logger.debug(
            "Existing user started bot: telegram_id=%d", user.telegram_id
        )
        await message.answer(
            f"Welcome back, <b>{message.from_user.full_name}</b>! 👋\n\n"
            "Use the menu to browse our catalog."
        )
