from aiogram.fsm.state import State, StatesGroup


class AdminState(StatesGroup):

    main_menu = State()
    mailing = State()
