from . import start, mailing

from aiogram import Router

def admin_router() -> Router:
    router = Router()
    router.include_router(start.router)
    router.include_router(mailing.router)

    return router