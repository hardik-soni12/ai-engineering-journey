from fastapi import FastAPI
from .core.config import settings
from .modules.ai.routes import router as ai_chat_router


def create_app() -> FastAPI:

    app = FastAPI(
        title=settings.APP_NAME,
        summary=settings.SUMMARY,
        debug=settings.DEBUG,
    )

    app.include_router(ai_chat_router, prefix=settings.API_PREFIX, tags=['AI_chats_system'])

    return app


app = create_app()