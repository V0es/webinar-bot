from . import start

from aiogram import Router

def admin_router() -> Router:
    router = Router()
    router.include_router(start.router)

    return router