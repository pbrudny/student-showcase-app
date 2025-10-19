import os
import tempfile
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Import app, Base, get_db from your code
from app.main import app
from app.database import Base, get_db

# Create a temporary SQLite file for tests (recommended to persist file between sessions)
TEST_DB_FILE = tempfile.NamedTemporaryFile(prefix="test_db_", suffix=".sqlite", delete=False).name
TEST_DATABASE_URL = f"sqlite:///{TEST_DB_FILE}"

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def prepare_database():
    # Create tables for tests
    Base.metadata.create_all(bind=engine)
    yield
    # Teardown DB file
    try:
        os.unlink(TEST_DB_FILE)
    except OSError:
        pass


@pytest.fixture()
def db_session():
    """Provide a fresh DB session for each test (rollback/close afterwards)."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client(db_session, monkeypatch):
    """Provide a TestClient that uses the test DB session."""
    def _get_test_db():
        try:
            yield db_session
        finally:
            db_session.close()

    # Override dependency in FastAPI app
    monkeypatch.setattr("app.database.get_db", _get_test_db)
    with TestClient(app) as c:
        yield c
