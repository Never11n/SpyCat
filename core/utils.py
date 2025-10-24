import functools
import logging
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)

def handle_sqlalchemy_errors(func):
    """Decorator to handle SQLAlchemy errors"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except SQLAlchemyError as e:
            self_or_obj = args[0] if args else None
            db = getattr(self_or_obj, "db", None)

            if db is not None:
                db.rollback()

            logger.error(f"SQLAlchemy error in {func.__name__}: {e}", exc_info=True)
            raise e
    return wrapper