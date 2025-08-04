from aiogram.filters import Filter
from aiogram.types import Message, CallbackQuery

from sqlalchemy.orm import sessionmaker

from bot.exceptions import UserNotFoundException

from bot.config import config


class IsAdmin(Filter):

    def __init__(self) -> None:
        pass

    async def __call__(self, event: Message | CallbackQuery) -> bool:
        return event.from_user.id in config.admin_ids
