from . import start, webinar_programm, register

from aiogram import Router


def users_router() -> Router:
    router = Router()
    router.include_router(start.router)
    router.include_router(webinar_programm.router)
    router.include_router(register.router)

    return router
