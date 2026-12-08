""" File responscible for routing all company related HTTP request to server side Company Logic"""
from typing import Sequence
from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.models import Company,Role
from app.database import  SessionDep
from app.schemas import CompanyOut, RoleOut,CompanyIn
from app.services.companies import read_all_companies,read_roles_within_company


router = APIRouter()

## Essentially the router lets me seperate "Business Logic" like validating fields and reading database logic, \
 # from interacting with HTTP request and responses.

@router.get("/companies",response_model=list[CompanyOut])
def get_companies(session:SessionDep)-> Sequence[Company]:
    """ Function to return the list of companies"""
    return read_all_companies(session)

@router.get("/companies/{company_id}/roles",response_model=list[RoleOut])
def get_roles(session:SessionDep,company_id:int)-> Sequence[Role]:
    """ Function to return all selected company id"""
    return read_roles_within_company(session,company_id)

@router.post("/companies",response_model=CompanyOut)
def create_company(session:SessionDep,company : CompanyIn) -> Company:
    """ Should ccreate a company row/object using SQLAlchemy """
    stmt = select(Company).where(Company.name == company.name.strip() )
    if session.scalars(stmt).first() is None:
        new_company = Company(name = company.name)
        session.add(new_company)
        session.commit()
        return new_company
    else:
        raise HTTPException(status_code=409,detail="Company already exists")
