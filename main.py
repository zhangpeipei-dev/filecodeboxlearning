from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from core.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("正在启动应用")
    await init_db()
    logger.info("应用启动成功")

    try:
        yield
    
    finally:
        logger.info("正在关闭应用")

        logger.info("应用已经关闭")


app = FastAPI(lifespan=lifespan)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        port=8000,
        reload=False
    )