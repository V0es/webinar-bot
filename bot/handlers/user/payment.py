import json
from yookassa import Configuration, Payment
from bot.config import config

def create_payment(price: int, description: str):
    payment_data = Payment.create(
        {
            'amount': {'value': f'{price}.00', 'currency': 'RUB'},
            "confirmation": {"type": "redirect", "return_url": "https://t.me/get_soap_course_bot"},
            "capture": True,
            "description": description,
        }
    )
    return json.loads(payment_data.json())