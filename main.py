import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.v1.cat import cat_router
from api.v1.mission import mission_router
from core.db.connection import init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        init_db()
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise

    yield

    logger.info("Application shutdown")
app = FastAPI(title="SpyCat API", version="1.0", lifespan=lifespan)

@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Health-check endpoint for load-balancers."""
    return {"status": "ok"}

app.include_router(cat_router)
app.include_router(mission_router)
