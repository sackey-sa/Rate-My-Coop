""" File responsible for company based logic.(Allocating,Validating, and Returning Company Data)"""
from typing import Sequence
from fastapi import HTTPException
from app.models import Review,Role,Company
from app.database import SessionDep
from sqlalchemy import select
from sqlalchemy.orm import selectinload



## USE THIS FILE FOR EDIT REVIEW FUCNTIONS AND OTHER NEEDS

def fetch_all_company_reviews(session:SessionDep,
                              company_id:int,
                              role_id : int | None) -> Sequence[Review]:
    """ Function is responscible for allocating all the reviews that """

    company = session.get(Company,company_id)

    if company is None:
        raise HTTPException(status_code=404,detail="This company does not exist")

    stmt = (select(Review).options(selectinload(Review.role).selectinload(Role.company))
            .join(Review.role)
            .where(Role.company_id == company_id))

    if role_id is not None:
        stmt = stmt.where(Review.role_id == role_id)

    reviews = session.scalars(stmt).all()
    return reviews



def read_reviews_for_role(session:SessionDep,role_id :int)-> Sequence[Review]:
    """Reads and reproduces all the reviews about a specfic role"""

    role = session.get(Role,role_id)

    if role is None:
        raise HTTPException(status_code=404,detail="This role does not exist")

    stmt =(select(Review).options(selectinload(Review.role).selectinload(Role.company))
            .where(Review.role_id == role_id ))

    selected_reviews = session.scalars(stmt).all()
    return selected_reviews

def most_recent_reviews(session:SessionDep,limit : int ) -> Sequence[Review]:
    """ Retrieves most recent reviews, limited by query parameter"""

    if limit <= 0 :
        raise HTTPException(status_code= 404,detail="reviews cannot be set below 0")

    stmt = (select(Review)
            .options(selectinload(Review.role).selectinload(Role.company))
            .order_by(Review.created_at.desc())
            .limit(limit=limit)
            )

    selected_reviews = session.scalars(stmt).all()
    return selected_reviews
