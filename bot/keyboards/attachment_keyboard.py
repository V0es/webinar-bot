from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_attachment_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(row_width=1, inline_keyboard=[
        [
            InlineKeyboardButton(text='ПОДАРОК', url='https://xn--80agcrahhcxcbbi5j.xn--p1ai/inki_bestie'),
        ],
    ])
