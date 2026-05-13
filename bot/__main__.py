import asyncio
import logging

from bot.handlers.user.start import router as start_router
from bot.loader import bot, dp
from bot.middlewares.db_session import DbSessionMiddleware
from bot.utils.logging import setup_logging

logger = logging.getLogger(__name__)


async def on_startup() -> None:
    logger.info("Bot is starting up...")
    bot_info = await bot.me()
    logger.info("Bot started: @%s (id=%d)", bot_info.username, bot_info.id)


async def on_shutdown() -> None:
    logger.info("Bot is shutting down...")
    await bot.session.close()


async def main() -> None:
    setup_logging()

    # Register middlewares
    dp.message.middleware(DbSessionMiddleware())
    dp.callback_query.middleware(DbSessionMiddleware())

    # Register routers
    dp.include_router(start_router)

    # Register lifecycle hooks
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    # Start polling
    logger.info("Starting bot polling...")
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())
