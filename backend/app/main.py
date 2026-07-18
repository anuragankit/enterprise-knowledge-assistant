from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings
from app.core.logging import logger

logger.info("Starting Enterprise Knowledge Assistant...")

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

app.include_router(health_router)

logger.info("Application initialized successfully.")