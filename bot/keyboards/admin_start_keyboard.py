from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def get_admin_start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(row_width=1, inline_keyboard=[
        [
            InlineKeyboardButton(text='Рассылка', callback_data='mailing'),
        ],
        [
            InlineKeyboardButton(text='Статус оплаты пользователей', callback_data='users_paid_status'),
        ],
        [
            InlineKeyboardButton(text='Сообщения', callback_data='messages_support'),
        ],
        
    ])
