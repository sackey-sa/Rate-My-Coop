""" File responsible for company based logic.(Allocating,Validating, and Returning Company Data)"""
from typing import Sequence
from app.models import Review,Role
from app.database import SessionDep
from sqlalchemy import select



## USE THIS FILE FOR EDIT REVIEW FUCNTIONS AND OTHER NEEDS

def fetch_all_company_reviews(session:SessionDep,
                              company_id:int,
                              role_id : int | None) -> Sequence[Review]:
    """ Function is responscible for allocating all the reviews that """
    stmt = (select(Review)
            .join(Review.role)
            .where(Role.company_id == company_id))

    if role_id is not None:
        stmt = stmt.where(Review.role_id == role_id)

    reviews = session.scalars(stmt).all()
    return reviews



def read_reviews_for_role(session:SessionDep,role_id :int)-> Sequence[Review]:
    """Reads and reproduces all the reviews about a specfic role"""

    stmt =(select(Review)
            .where(Review.role_id == role_id ))

    selected_reviews = session.scalars(stmt).all()
    return selected_reviews
