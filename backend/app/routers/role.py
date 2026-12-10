""" File responsible for routing role specific HTTP request to services and back"""
from fastapi import APIRouter,HTTPException
from sqlalchemy import select
from app.models import Company,Role
from app.database import SessionDep
from app.schemas import RoleOut,RoleIn



router = APIRouter()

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
