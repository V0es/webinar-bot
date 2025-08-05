from typing import List

from aiogram import types, Router, Bot, F
from aiogram.fsm.context import FSMContext

from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.models import User
from bot.filters import IsAdmin
from bot.states import AdminState

from bot.utils.validators import validate_phone_number, validate_order_amount

from bot.db.requests import get_user_by_phone_number

from bot.exceptions import UserNotFoundException

from bot.keyboards import (get_back_to_main_menu_keyboard as back_to_mainmenu_kb,
                           get_mailing_recievers_keyboard as mailing_kb,
                           get_mailing_attachment_keyboard as mailing_attach_kb,
                           get_attachment_keyboard as attachment_kb
                           )

from bot.db.requests import get_all_users, get_paid_users, get_unpaid_users


router = Router()


@router.callback_query(F.data == 'mailing', IsAdmin())
async def mailing(callback: types.CallbackQuery, state: FSMContext):
    await state.set_state(AdminState.mailing)
    await callback.message.edit_text(
        'Выберете, каким категориям пользователей вы хотите сделать рассылку',
        reply_markup=mailing_kb()
    )
    await callback.answer()


@router.callback_query(AdminState.mailing, IsAdmin())
async def process_mailing(callback: types.CallbackQuery, state: FSMContext, session: AsyncSession):
    if callback.data == 'to_paid':
        users = await get_paid_users(session)
    elif callback.data == 'to_unpaid':
        users = await get_unpaid_users(session)
    else:
        users = await get_all_users(session)
    await state.update_data(mailing_users=users)
    await state.set_state(AdminState.choose_mailing_attach)
    await callback.message.edit_text(
        'Отметьте, прикреплять ли кнопку к сообщениям, а затем введите текст рассылки',
        reply_markup=mailing_attach_kb()
    )
    await callback.answer()

@router.callback_query(AdminState.choose_mailing_attach, IsAdmin())
async def mailing_attach(callback: types.CallbackQuery, state: FSMContext):
    if callback.data == 'attach':
        await state.update_data(attach=True)
    elif callback.data == 'no_attach':
        await state.update_data(attach=False)
    await state.set_state(AdminState.enter_mailing_text)
    await callback.message.edit_reply_markup(
        reply_markup=back_to_mainmenu_kb()
    )
    await callback.answer()

@router.message(AdminState.enter_mailing_text, IsAdmin())
async def enter_mailing_message(message: types.Message, state: FSMContext, bot: Bot):
    answer = message.text
    await state.update_data(msg_text=answer)
    try:
        reciever_num = await send_mails(state, bot)
    except Exception as e:
        print(e)
        return
    if not reciever_num:
        await message.answer('Не удалость провести рассылку - нет получателей из данной категории.')
    else:
        await message.answer(
            f'Рассылка произведена. Количество получателей: {reciever_num}',
            reply_markup=back_to_mainmenu_kb()
        )

async def send_mails(state: FSMContext, bot: Bot) -> int:
    data = await state.get_data()
    users: List[User] = data.get('mailing_users')
    print(users)
    msg_text = data.get('msg_text')
    attach = data.get('attach')

    attach_kb = attachment_kb() if attach else None

    for user in users:
        await bot.send_message(user.user_id, msg_text, reply_markup=attach_kb)

    return len(users)


