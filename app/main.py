from fastapi import FastAPI

from app.core.config import get_settings
from app.routes.chat import router as chat_router
from app.routes.health import router as health_router
from app.routes.topic_chat import router as topic_chat_router
from app.routes.topics import router as topics_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    debug=settings.app_debug,
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(topics_router)
app.include_router(topic_chat_router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Topic Tutor API is running"}