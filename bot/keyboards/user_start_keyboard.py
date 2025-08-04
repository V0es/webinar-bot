from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_unregistered_start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(row_width=1, inline_keyboard=[
        [
            InlineKeyboardButton(text='Зарегистирироваться', callback_data='register')
        ],
        [
            InlineKeyboardButton(text='Программа вебинара', callback_data='webinar_program')
        ]

    ])


def get_registered_start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(row_width=1, inline_keyboard=[
        [
            InlineKeyboardButton(text='Войти в главное меню', callback_data='main_menu')
        ]
    ])
