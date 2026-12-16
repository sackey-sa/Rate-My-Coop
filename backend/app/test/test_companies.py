"""File dedicated to all company related test and metadata"""
from fastapi.testclient import TestClient


def test_companies_getter(client : TestClient) -> None:
    """ Verify company list API route"""
    response = client.get("/companies")
    assert response.status_code == 200
    assert response.json() == []

def test_company_creator(client : TestClient) -> None:
    """ Verify company creator endpoint functionality"""
    response = client.post("/companies",json={"name":"equate"})
    assert response.status_code == 200
    body =  response.json()
    assert body["name"] == "equate"
    assert isinstance(body["company_id"],int)

def test_created_company_is_listed(client:TestClient) -> None:
    """ Verify that post route actually list company within db """

    client.post("/companies",json={"name":"Bowl & Basket"})
    response = client.get("/companies")
    companies = [company["name"] for company in response.json()]
    assert companies == ["Bowl & Basket"]

    
## Edge Cases,multiple companies, same names, case sensitivity etc 

def test_case_sensitive_creation(client : TestClient) -> None:
    """ Confirm 409 for duplicate names and case-insensitive matches"""
    initial_response =  client.post("/companies",json={"name":"Cisco"})
    assert initial_response.status_code == 200

    second_response = client.post("/companies",json={"name": "Cisco"})
    assert second_response.status_code == 409

    third_response = client.post("/companies",json={"name":"cisco"})
    assert third_response.status_code == 409

    fourth_response = client.post("/companies",json={"name":"cISCO"})
    assert fourth_response.status_code == 409 

def test_invalid_name_type(client:TestClient) -> None:
    """ Confirm that the create companies endpoint validation matches"""
    
    initial_response = client.post("/companies",json={"name": 444})
    assert initial_response.status_code == 422