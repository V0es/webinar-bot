from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_yookassa_pay_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(row_width=1, inline_keyboard=[
        [
            InlineKeyboardButton(text='Оплатить через ЮКаssa', callback_data='yookassa_pay'),
        ]
    ])
