from collections.abc import Iterator

from sqlalchemy.orm import Session

from app.db import SessionLocal


def get_db() -> Iterator[Session]:
    """Request-scoped DB session. get_current_user ar plan guards Phase 2/7-e ekhane add hobe."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
