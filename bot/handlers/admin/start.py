from aiogram import types, Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.engine import session_pool
from bot.filters import IsRegistered, IsAdmin
from bot.keyboards import get_admin_start_keyboard


router = Router()


@router.message(CommandStart(), IsAdmin())
@router.callback_query(F.data == 'main_menu', IsAdmin())
async def start_admin(event: types.Message | types.CallbackQuery, state: FSMContext, session: AsyncSession) -> None:
    msg_text = 'Админ-панель бота'
    start_kb = get_admin_start_keyboard()

    await state.clear()

    if isinstance(event, types.Message):

        await event.answer(
            msg_text,
            reply_markup=start_kb
        )
    else:
        await event.message.edit_text(
            msg_text,
            reply_markup=start_kb
        )
        await event.answer()