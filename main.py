import time
from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger
from tortoise import Tortoise

from core.database import init_db, db_startup_lock
from core.config import ensure_settings_now, refresh_settings
from core.settings import settings
from core.utils import hash_password, is_password_hashed
from apps.base.models import KeyValue
from apps.base.utils import ip_limit

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("正在启动应用")
    await init_db()
    async with db_startup_lock():
        await load_config()
    logger.info("应用启动成功")

    try:
        yield
    
    finally:
        logger.info("正在关闭应用")
        await Tortoise.close_connections()
        logger.info("应用已经关闭")

async def load_config():
    await ensure_settings_now()
    await KeyValue.update_or_create(
        key="sys_start", defaults={"value": int(time.time() * 1000)}
    )

    await refresh_settings()

    await migrate_password_to_hash()

    ip_limit["error"].minutes = settings.errorMinute
    ip_limit["error"].count = settings.errorCount
    ip_limit["upload"].minutes = settings.uploadMinute
    ip_limit["upload"].count = settings.uploadCount


async def migrate_password_to_hash():
    if not is_password_hashed(settings.admin_token):
        hashed = hash_password(settings.admin_token)
        config_record = await KeyValue.filter(key="settings").first()
        settings.admin_token = hashed
        if config_record and config_record.value:
            config_record.value["admin_token"] = hashed
            await config_record.save()
            logger.info("已将管理员密码迁移为哈希存储")

app = FastAPI(lifespan=lifespan)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        port=8000,
        reload=False,
        log_level="debug"
    )