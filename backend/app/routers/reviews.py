""" File responsible for managing review specific HTTPRequest """
from fastapi import APIRouter,HTTPException
from app.models import Role,User,Review
from app.database import  SessionDep
from app.schemas import ReviewOut,ReviewIn

router = APIRouter()


@router.post("/reviews",response_model=ReviewOut)
def create_review(session:SessionDep,review:ReviewIn)-> Review:
    """ Should create a new review Row/Object using SQLAlchemy"""


    if session.get(Role,review.role_id) is None:
        raise HTTPException(status_code=404,detail="This role dosen't exist")

    if session.get(User,review.user_id) is None:
        raise HTTPException(status_code=404)

    term_text = f"{review.term.season.value}{review.term.year}"

    new_review = Review(star_rating = review.star_rating,term = term_text,
                        review_body = review.review_body,role_id = review.role_id,
                        user_id = review.user_id,anonymous_flag = review.anonymous_flag)

    session.add(new_review)
    session.commit()
    return new_review