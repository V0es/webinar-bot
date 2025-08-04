from aiogram.filters import Filter
from aiogram.types import Message, CallbackQuery

from sqlalchemy.orm import sessionmaker

from bot.db.requests import get_user_by_id
from bot.exceptions import UserNotFoundException


class IsPaid(Filter):
    def __init__(self, session_pool: sessionmaker) -> None:
        self.session_pool = session_pool

    async def __call__(self, event: Message | CallbackQuery) -> bool:

        async with self.session_pool() as session:
            try:
                if isinstance(event, Message):
                    user = await get_user_by_id(session, event.from_user.id)
                else:
                    user = await get_user_by_id(session, event.from_user.id)
                return user.is_paid

            except UserNotFoundException:
                return False
