from aiogram.fsm.state import State, StatesGroup


class AdminState(StatesGroup):

    main_menu = State()
    mailing = State()
    choose_mailing_attach = State()
    enter_mailing_text = State()
