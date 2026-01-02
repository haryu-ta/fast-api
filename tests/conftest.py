import os
import sys
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from app.models import Base, Player
from app.main import app
from app.api.dependecies import get_db
from app.auth.dependencies import get_current_user

app_dir = os.path.join(
    os.path.dirname(__file__),
    "..",
)
sys.path.append(app_dir)


@pytest.fixture()
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)

    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    try:
        player1 = Player(
            id=1,
            name="Test Player 1",
            team="Test Team",
            title="MVP",
            description="A test player",
        )
        player2 = Player(
            id=2, name="Test Player 2", team="Test Team", title=None, description=None
        )
        db.add(player1)
        db.add(player2)
        db.commit()
        yield db
    finally:
        db.close()
        engine.dispose()


@pytest.fixture()
def user_fixture():
    return "itamura.ryohei@mail.com"


@pytest.fixture()
def client_fixture(session_fixture: Session, user_fixture: str):

    def override_get_db():
        try:
            yield session_fixture
        finally:
            pass

    def override_get_current_user():
        return user_fixture

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = override_get_current_user

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()
