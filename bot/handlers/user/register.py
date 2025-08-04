from aiogram.types import Message, ReplyKeyboardRemove

from bot.db.models import User
from bot.filters import IsRegistered
from bot.states import Register
from bot.keyboards import (confirm_otp_keyboard as confirm_otp_kb,
                                    get_registered_start_keyboard as reg_start_kb,
                                    get_back_to_main_menu_keyboard as back_to_mainmenu_kb,
                           get_share_contact_keyboard as share_contact_kb)

from bot.db.requests import add_user

from aiogram.fsm.context import FSMContext
from aiogram import types, Router, F

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from bot.exceptions import UserAlreadyExists, UserNotFoundException

from bot.utils.otp import generate_otp
from bot.utils.web import sms_auth
from bot.utils.validators import validate_email, validate_fullname, validate_phone_number

from bot.db.engine import session_pool


router = Router()


@router.callback_query(F.data == 'register', ~IsRegistered(session_pool))
async def register(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer(
        'Поделитесь контактом, чтобы зарегистрироваться',
        reply_markup=share_contact_kb()
    )
    await state.set_state(Register.share_contact)
    await callback.answer()

@router.message(Register.share_contact)
async def get_contact(message: types.Message, state: FSMContext, session: AsyncSession):
    user = User(
        user_id=message.contact.user_id,
        fullname=message.contact.first_name + message.contact.last_name,
        phone_number=message.contact.phone_number
    )
    await message.answer(str(user))

    try:
        await add_user(session, user)
    except UserAlreadyExists:
        await message.answer('Пользователь с такими данными уже существует!', reply_markup=ReplyKeyboardRemove())
        await state.clear()
        return
    await state.clear()
    await message.answer(
        f'Отлично, {message.contact.first_name}, регистрация завершена.',
        reply_markup=back_to_mainmenu_kb()
    )


