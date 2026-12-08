""" Service file responscible for creating,validating, and returning role specific data"""
from typing import Sequence
from app.models import Review
from app.database import SessionDep
from sqlalchemy import select




def read_reviews_for_role(session:SessionDep,role_id :int)-> Sequence[Review]:
    """Reads and reproduces all the reviews about a specfic role"""

    stmt =(select(Review)
            .where(Review.role_id == role_id ))

    selected_reviews = session.scalars(stmt).all()
    return selected_reviews