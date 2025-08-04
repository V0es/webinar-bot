from aiogram.fsm.state import State, StatesGroup


class Register(StatesGroup):
    share_contact = State()