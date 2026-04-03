import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine

from api import database as db_module
from api.app import create_app
from api.config import test_settings


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )
    db_module.engine = test_engine
    SQLModel.metadata.create_all(test_engine)
    app = create_app(test_settings)
    with TestClient(app) as test_client:
        yield test_client
    SQLModel.metadata.drop_all(test_engine)
