import logging
import asyncio
from aioredis import Redis

from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties
from aiogram.fsm.storage.redis import RedisStorage
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.enums import ParseMode
from aiogram.utils.token import TokenValidationError

from bot.config import config

from bot.handlers import get_handlers_router
from bot.middlewares import register_middlewares

from bot.db.engine import session_pool, engine, proceed_schemas
from bot.db.base import BaseModel


logger = logging.getLogger(__name__)

async def main() -> None:

    logging.basicConfig(
        level=logging.INFO,
        filename='./bot.log',
        encoding='utf-8',
        format='%(asctime)s %(levelname)s %(message)s',
        datefmt='%d/%m/%Y %H:%M:%S',
        force=True
    )

    # Get redis instance
    if config.bot_fsm_storage == 'memory':
        # Initialize memory storage
        storage = MemoryStorage()
        logger.info('Memory storage initialized')
    
    elif config.bot_fsm_storage == 'redis':
        redis = Redis(
            host=config.redis_host,
            port=config.redis_port,
            username=config.redis_username or None,
            password=config.redis_password or None
        )
        # Initialize redis storage
        storage = RedisStorage(redis=redis)
        logger.info('Redis storage initialized')
    else:
        logger.critical('FSM storage type is not specified or not supported')
        return
    # Initialize bot and dispatcher
    dp = Dispatcher(storage=storage)
    logger.info('Dispatcher initialized')
    
    try:
        default = DefaultBotProperties(parse_mode=ParseMode.HTML)
        bot = Bot(token=config.bot_token, default=default)
        logger.info('Bot initialized')
    except TokenValidationError:
        logger.critical('Telegram bot token is invalid, unable to start bot')  # log message and return
        return

    await bot.delete_webhook(drop_pending_updates=True)
   
    await proceed_schemas(BaseModel.metadata, engine, config.debug)

    register_middlewares(dp, session_pool, bot)
    dp.include_router(get_handlers_router())
    
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
