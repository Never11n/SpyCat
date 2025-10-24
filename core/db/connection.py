import os
from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ---------------------------------------------------------------------------
# SQLAlchemy setup
# ---------------------------------------------------------------------------

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/spy",
)

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)

Base = declarative_base()

from . import models  # noqa: E402, F401


def get_db() -> Generator:
    """FastAPI dependency that yields DB session and ensures close."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db() -> None:
    """Create all tables based on SQLAlchemy models. Called at startup."""
    from sqlalchemy.exc import SQLAlchemyError

    try:
        Base.metadata.create_all(bind=engine)
    except SQLAlchemyError as exc:  # pragma: no cover
        print(f"[DB] Failed to create tables: {exc}")
        raise
