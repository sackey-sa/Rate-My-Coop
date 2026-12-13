""" File responsible for managing review specific HTTPRequest """
from typing import Sequence,Annotated
from fastapi import APIRouter,HTTPException,Query
from app.models import Role,User,Review
from app.database import  SessionDep
from app.schemas import ReviewOut,ReviewIn
from app.services.reviews import read_reviews_for_role,fetch_all_company_reviews,most_recent_reviews

router = APIRouter()


@router.get("/roles/{role_id}/reviews",response_model=list[ReviewOut])
def get_review(session:SessionDep,role_id:int)-> Sequence[Review]:
    """ Function to return return all selected reviews for a role"""
    try:
        return read_reviews_for_role(session,role_id)
    except HTTPException as exc:
        raise HTTPException(status_code=404,detail="This role does not exist") from exc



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

@router.get("/companies/{company_id}/reviews",response_model=list[ReviewOut])
def get_company_reviews(session:SessionDep,
                        company_id:int,
                        role_id : int | None = None) -> Sequence[Review]:
    """ Router function to return all the company based reviews """
    try:
        return fetch_all_company_reviews(session=session,company_id=company_id,role_id=role_id)
    except HTTPException as exc :
        raise HTTPException(status_code=404,detail="This company does not exist") from exc


@router.get("/reviews/recent",response_model=list[ReviewOut])
def get_recent_reviews(session:SessionDep,limit:Annotated[int,Query(ge = 10)] = 10) -> Sequence[Review]:
    """ Router function to return 10 or more most recent reviews"""
    try:
        return most_recent_reviews(session=session,limit=limit)
    except HTTPException as exc :
        raise HTTPException(status_code=404,detail= "Limit is invalid" ) from exc
     