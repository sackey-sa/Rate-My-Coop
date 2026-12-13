"""File dedicated to all company related test and metadata"""
from fastapi.testclient import TestClient


def test_companies_getter(client : TestClient) -> None:
    """ Verify company list API route"""
    response = client.get("/companies")
    assert response.status_code == 200
    assert response.json() == []
    
