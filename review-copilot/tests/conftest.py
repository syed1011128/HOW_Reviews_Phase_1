import pytest
from sqlalchemy.orm import sessionmaker

from app.db import Base, make_engine
from app import models  # noqa: F401


@pytest.fixture()
def db():
    """In-memory SQLite, FK enforcement on."""
    engine = make_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)()
    try:
        yield session
    finally:
        session.close()
        engine.dispose()
