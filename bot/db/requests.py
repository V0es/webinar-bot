import logging

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from asyncpg.exceptions import UniqueViolationError

from typing import Dict, Sequence, List

from bot.db.models import User

from bot.config import config

from bot.exceptions import UserNotFoundException, UserAlreadyExists


async def add_user(session: AsyncSession, user: User) -> None:
    try:
        session.add(user)
    except UniqueViolationError:
        raise UserAlreadyExists

    await session.commit()
    logging.info(f'User : {user} added')


async def get_all_users(session: AsyncSession) -> Sequence[User]:
    result = await session.execute(select(User))
    return result.scalars().all()


async def get_user_by_phone_number(session: AsyncSession, phone_number: str) -> User | None:
    result = await session.execute(select(User).where(User.phone_number == phone_number))
    user = result.scalar_one_or_none()
    if not user:
        raise UserNotFoundException
    return user


async def get_user_by_id(session: AsyncSession, user_id: int) -> User:
    result = await session.execute(select(User).where(User.user_id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise UserNotFoundException
    return user


async def delete_all(session: AsyncSession) -> None:
    await session.execute(delete(User).where(User.id >= 1))
    await session.commit()
    logging.critical('DELETED ALL USERS')


async def delete_user(session: AsyncSession, user: User) -> None:
    await session.execute(delete(User).where(User == user))
    await session.commit()
    logging.warning(f'DELETED USER: {user}')

async def set_paid_status(session: AsyncSession, user_id: int, is_paid: bool) -> None:
    await session.execute(update(User).where(User.user_id == user_id).values(is_paid=is_paid))
    await session.commit()
    logging.info(f'User {user_id} paid status set to {is_paid}')


async def _get_users_by_paid_status(session: AsyncSession, paid_status: bool) -> List[User]:
    result = await session.execute(select(User).where(User.is_paid == paid_status))
    users = list(result.scalars().all())
    return users


async def get_paid_users(session: AsyncSession) -> List[User]:
    return await _get_users_by_paid_status(session, paid_status=True)


async def get_unpaid_users(session: AsyncSession) -> List[User]:
    return await _get_users_by_paid_status(session, paid_status=False)
