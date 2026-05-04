import asyncio

from loguru import logger

from core.config import refresh_settings


async def delete_expire_files():
    while True:
        try:
            await refresh_settings()
            # file_storage

        except Exception as e:
            logger.error(e)
        finally:
            await asyncio.sleep(600)