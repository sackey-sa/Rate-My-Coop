""" File dedicated to testing all role related routes"""
from typing import Any
from fastapi.testclient import TestClient
from app.schemas import RoleIn
from app.industries import RoleCategory

def create_role_metadata(companies:dict[str,list[Any]]) -> list[RoleIn]:
    """ Create role function to resuse throughout these test and others"""
    role_one = RoleIn(title="Software Engineering",
                      category=RoleCategory.TECHNOLOGY
                      ,company_id=companies["companies"][0]["company_id"])
    role_two = RoleIn(title="Nurse Practitioner",
                      category=RoleCategory.HEALTHCARE,
                      company_id=companies["companies"][1]["company_id"])
    role_three = RoleIn(title="Process Automation Engineer",
                            category=RoleCategory.TECHNOLOGY,
                            company_id=companies["companies"][3]["company_id"])
    role_four = RoleIn(title="Data Analyst",
                       category=RoleCategory.BUSINESS,
                       company_id=companies["companies"][4]["company_id"])
    role_five = RoleIn(title="Data Analyst",
                       category=RoleCategory.BUSINESS,
                       company_id=companies["companies"][0]["company_id"])


    roles = [role_one,role_two,role_three,role_four,role_five]
    return roles

def test_role_creation(client:TestClient,companies:dict[str,list[Any]]) -> None:
    """ Function responscible for testing the happy route for creating roles"""
    roles = create_role_metadata(companies=companies)

    for role in roles:
        response = client.post("/roles",json = {"title" :role.title,
                                            "category":role.category,"company_id":role.company_id })
        assert response.status_code == 200

## Now test the two unhappy paths, company not existing, and the role already existing

def test_role_creation_404(client:TestClient)-> None:
    """ Function to test the 404 response from role route """

    role_one_invalid = RoleIn(title="Software Engineering",
                              category=RoleCategory.ARTS_MEDIA,
                              company_id=17)
    role_two_invalid = RoleIn(title="BLAHBLAH",category=RoleCategory.TECHNOLOGY,company_id=20)

    roles =[role_one_invalid,role_two_invalid]

    for role in roles:
        response = client.post("/roles",json={"title":role.title,
                                              "category":role.category,
                                              "company_id":role.company_id})
        assert response.status_code == 404

## More unique now need to test that creating a role under the same

def test_role_creation_409(client:TestClient,companies:dict[str,list[Any]])->None:
    """ Test 409 response from role route, INCLUDING case sensitvity"""

    roles = create_role_metadata(companies=companies)


    for role in roles:
        response = client.post("/roles",json={"title":role.title,
                                            "category":role.category,
                                             "company_id":role.company_id})
        assert response.status_code == 200

    for role in roles:
        response = client.post("/roles",json={"title":role.title,
                                                "category":role.category,
                                                 "company_id":role.company_id})
        assert response.status_code == 409


def test_role_creation_409_case_sensitivity(client:TestClient,companies:dict[str,list[Any]])->None:
    """ Test 409 response from role route, INCLUDING case sensitvity"""

    roles = create_role_metadata(companies=companies)


    for role in roles:
        response = client.post("/roles",json={"title":role.title,
                                            "category":role.category,
                                             "company_id":role.company_id})
        assert response.status_code == 200

    for role in roles:
        response = client.post("/roles",json={"title":role.title.upper(),
                                                "category":role.category,
                                                 "company_id":role.company_id})
        assert response.status_code == 409
