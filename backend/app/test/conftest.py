"""Set up file for testing through pytest and FASTAPI"""
from typing import Any
from collections.abc import Generator
import os
import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import URL,create_engine
from sqlalchemy.orm import Session, sessionmaker
from app.main import app
from app.models import Base
from app.database import get_session


# # Test Engine

load_dotenv()

password = os.getenv("DB_PASSWORD")
DATABASE_TEST_URL:  URL = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="127.0.0.1",
    port=3306,
    database="ratemycoop_test")

test_engine = create_engine(DATABASE_TEST_URL)
TEST_SESSION = sessionmaker(bind=test_engine)

def get_test_session() -> Generator[Session]:
    """ Generates new connections to the test database per test file"""
    test_db = TEST_SESSION()
    try:
        yield test_db
    finally:
        test_db.close()


## Client Fixture

@pytest.fixture
def client() -> Generator[TestClient]:
    """ Client setup for FASTAPI testing schematic"""
    Base.metadata.create_all(test_engine)
    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app=app)
    del app.dependency_overrides[get_session]
    Base.metadata.drop_all(test_engine)

@pytest.fixture
def companies(client:TestClient) -> dict[str,list[Any]]:
    """ Reusable fixture to create multiple companies for role and review testing"""
    company_names = ["Moderna","Lutron","Boston Children","Microsoft","Samsung"]
    created_companies = []

    for name in company_names:
        response = client.post("/companies",json={"name":name})
        assert response.status_code == 200
        created_companies.append(response.json())

    return {"companies":created_companies}
