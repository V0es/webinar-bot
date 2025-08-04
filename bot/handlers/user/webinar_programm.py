from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext

from bot.states import UserState
from bot.keyboards.back_to_mainmenu import get_back_to_main_menu_keyboard as mainmenu_kb

router = Router()


@router.callback_query(F.data == 'webinar_program')
async def webinar_program(callback: types.CallbackQuery, state: FSMContext):
    await state.set_state(UserState.webinar_programm)
    await callback.message.edit_text(
        '*Программа вебинара*',
        reply_markup=mainmenu_kb()
    )