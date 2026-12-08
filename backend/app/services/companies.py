""" File responsible for company based logic.(Allocating,Validating, and Returning Company Data)"""
from typing import Sequence
from fastapi import HTTPException
from sqlalchemy import select
from app.models import Company,Role
from app.database import SessionDep
from app.schemas import CompanyIn



def read_all_companies(session:SessionDep)-> Sequence[Company]:
    """ Reads and reproduces all the companies in our database"""
    companies = session.scalars(select(Company)).all()
    return companies

def read_roles_within_company(session:SessionDep,company_id : int)-> Sequence[Role]:
    """ Reads and reproduces all the roles within a specific company"""
    stmt = (select(Role)
            .where(Role.company_id == company_id))

    selected_roles = session.scalars(stmt).all()
    return selected_roles


def create_company(session:SessionDep,company:CompanyIn) -> Company:
    """ Function to create a company object, purely business logic"""
    stmt = select(Company).where(Company.name == company.name.strip() )
    if session.scalars(stmt).first() is None:
        new_company = Company(name = company.name)
        session.add(new_company)
        session.commit()
        return new_company
    else:
        raise HTTPException(status_code=409,detail="Company already exists")
