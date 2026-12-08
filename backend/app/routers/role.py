""" File responsible for routing role specific HTTP request to services and back"""
from typing import Sequence
from fastapi import APIRouter,HTTPException
from sqlalchemy import select
from app.models import Company,Role,Review
from app.database import SessionDep
from app.schemas import RoleOut,ReviewOut,RoleIn
from app.services.role import read_reviews_for_role


router = APIRouter()


@router.get("/roles/{role_id}/reviews",response_model=list[ReviewOut])
def get_review(session:SessionDep,role_id:int)-> Sequence[Review]:
    """ Function to return return all selected reviews for a role"""
    return read_reviews_for_role(session,role_id)


@router.post("/roles",response_model=RoleOut)
def create_role(session:SessionDep,role:RoleIn)-> Role:
    """Should create a Role row/Object using SqlAlchemy"""
    stmt = select(Role).where(Role.company_id == role.company_id,Role.title == role.title)


    if session.get(Company,role.company_id) is None:
        raise HTTPException(status_code=404,detail="This company dosen't exist")

    if session.scalars(stmt).first() is None:
        new_role = Role(title = role.title.strip(),category =
                        role.category,company_id = role.company_id)
        session.add(new_role)
        session.commit()
        return new_role
    else:
        raise HTTPException(status_code=409,
                            detail="This role already exists for the selected company")
