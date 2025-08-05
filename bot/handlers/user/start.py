from aiogram.fsm.context import FSMContext

from bot.keyboards import (get_registered_start_keyboard as reg_start_kb,
                           get_unregistered_start_keyboard as unreg_start_kb,
                           get_yookassa_pay_keyboard as get_pay_kb)

from bot.filters import IsRegistered, IsAdmin, IsPaid

from bot.db.engine import session_pool

from bot.states import UserState

from aiogram import types, Router, F
from aiogram.filters import CommandStart

router = Router()


@router.message(CommandStart(), ~IsRegistered(session_pool))
@router.callback_query(F.data == 'main_menu', ~IsRegistered(session_pool))
async def start_unregistered(event: types.Message | types.CallbackQuery, state: FSMContext) -> None:
    """
    Handler for start command if user is not registered
    """
    msg_text = '*Приветственное сообшение*'
    kb = unreg_start_kb()

    await state.clear()
    # await state.set_state(UserState.main_menu)

    if isinstance(event, types.Message):

        await event.answer(
            msg_text,
            reply_markup=kb
        )
    else:
        await event.message.edit_text(
            msg_text,
            reply_markup=kb
        )
        await event.answer()

# @router.callback_query(F.data == 'main_menu', ~IsRegistered(session_pool))
# async def to_unreg_menu(callback: types.CallbackQuery, state: FSMContext) -> None:
#     await state.clear()
#     await state.set_state(UserState.main_menu)
#     await callback.message.edit_text(
#         '*Приветственное сообшение*',
#         reply_markup=unreg_start_kb()
#     )
#     await callback.answer()



@router.message(CommandStart(), IsRegistered(session_pool), ~IsPaid(session_pool))
@router.callback_query(F.data == 'main_menu', IsRegistered(session_pool), ~IsPaid(session_pool))
async def start_registered_unpaid(event: types.Message | types.CallbackQuery, state: FSMContext) -> None:
    # todo: propagate to unpaid mainmenu
    await state.clear()

    msg_text = 'Для подтверждения места необходимо внести оплату'
    kb = get_pay_kb()
    """
    Handler for start command if user is registered and unpaid
    """
    if isinstance(event, types.Message):
        await event.answer(
            msg_text,
            reply_markup=kb
        )
    else:
        await event.message.edit_text(
            msg_text,
            reply_markup=kb
        )
        await event.answer()



@router.message(CommandStart(), IsRegistered(session_pool), IsPaid(session_pool))
@router.callback_query(F.data == 'main_menu')
async def start_registered_paid(message: types.Message) -> None:
    # todo: propagate to paid mainmenu
    pass
