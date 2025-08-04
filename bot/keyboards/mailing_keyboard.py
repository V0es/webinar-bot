from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_mailing_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='Оплатившим', callback_data='to_paid')
            ],
            [
                InlineKeyboardButton(text='Неоплатившим', callback_data='to_unpaid')
            ],
            [
                InlineKeyboardButton(text='Всем', callback_data='to_all')
            ],
            [
                InlineKeyboardButton(text='Вернуться в главное меню', callback_data='main_menu')
            ]
        ]
    )
