from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_telegram_id(self, telegram_id: int) -> User | None:
        """Get user by their Telegram ID."""
        stmt = select(User).where(User.telegram_id == telegram_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def create(
        self,
        telegram_id: int,
        full_name: str,
        username: str | None = None,
        is_admin: bool = False,
    ) -> User:
        """Create a new user."""
        user = User(
            telegram_id=telegram_id,
            full_name=full_name,
            username=username,
            is_admin=is_admin,
        )
        self.session.add(user)
        await self.session.flush()
        return user

    async def get_or_create(
        self,
        telegram_id: int,
        full_name: str,
        username: str | None = None,
    ) -> tuple[User, bool]:
        """Get existing user or create a new one. Returns (user, created)."""
        user = await self.get_by_telegram_id(telegram_id)
        if user:
            # Update info if changed
            changed = False
            if user.full_name != full_name:
                user.full_name = full_name
                changed = True
            if user.username != username:
                user.username = username
                changed = True
            if changed:
                await self.session.flush()
            return user, False

        user = await self.create(
            telegram_id=telegram_id,
            full_name=full_name,
            username=username,
        )
        return user, True
