from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.health import router as health_router
from app.api.chat import router as chat_router
from app.core.config import settings
from app.core.logging import logger
from app.api.documents import router as documents_router
import contextlib
from app.mcp.server import mcp

logger.info("Starting Enterprise Knowledge Assistant...")

print(
    """
========================================================

Enterprise Knowledge Assistant

✅ FastAPI
✅ Vertex AI
✅ Gemini 2.5 Flash
✅ FAISS
✅ RAG Pipeline

========================================================
"""
)

mcp_app = mcp.streamable_http_app()


@contextlib.asynccontextmanager
async def lifespan(app):
    async with mcp.session_manager.run():
        yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/mcp", mcp_app)


app.include_router(health_router)
app.include_router(chat_router)
app.include_router(documents_router)

logger.info("Application initialized successfully.")
