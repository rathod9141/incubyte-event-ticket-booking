import os
import tempfile
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

_fd, _dbfile = tempfile.mkstemp(suffix=".db")
os.close(_fd)
os.environ["DATABASE_URL"] = f"sqlite:///{_dbfile}"
os.environ["SECRET_KEY"] = "test-secret-key-that-is-long-enough-for-tests"

from app.database import Base, get_db
from app.main import app

TEST_ENGINE = create_engine(f"sqlite:///{_dbfile}", connect_args={"check_same_thread": False})
TestingSession = sessionmaker(bind=TEST_ENGINE, autoflush=False, autocommit=False)

@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=TEST_ENGINE)
    Base.metadata.create_all(bind=TEST_ENGINE)
    yield

@pytest.fixture
def client():
    def override_db():
        db = TestingSession()
        try: yield db
        finally: db.close()
    app.dependency_overrides[get_db] = override_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()

@pytest.fixture
def user_token(client):
    client.post("/api/auth/register", json={"name":"Test User","email":"user@example.com","password":"Password123"})
    token = client.post("/api/auth/login", json={"email":"user@example.com","password":"Password123"}).json()["access_token"]
    return token
