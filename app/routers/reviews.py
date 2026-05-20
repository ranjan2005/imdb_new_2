"""
reviews.py — Router for movie reviews.

NOTE: There is no auth system yet. Pass user_id as a query parameter
      for testing. In production this would come from a JWT token.
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.crud import reviews as crud
from app.schemas.reviews import ReviewCreate, ReviewOut

router = APIRouter()


@router.post("/", response_model=ReviewOut, status_code=201, summary="Submit a review")
def submit_review(
    data: ReviewCreate,
    user_id: int = Query(..., description="ID of the user submitting the review"),
    db: Session = Depends(get_db),
):
    """
    Create or update a review for a movie.
    One review per user per movie — submitting again updates the existing review.
    """
    return crud.upsert_review(db, data, user_id)


@router.get("/movie/{movie_id}", summary="Get reviews for a movie")
def get_movie_reviews(
    movie_id: int,
    limit: int = Query(5, ge=1, le=50),
    db: Session = Depends(get_db),
):
    """Get top N reviews for a movie, sorted by helpful_votes descending."""
    return crud.get_movie_reviews(db, movie_id, limit)


@router.get("/", response_model=ReviewOut, summary="Get a user's review for a movie")
def get_review(
    user_id: int = Query(...),
    movie_id: int = Query(...),
    db: Session = Depends(get_db),
):
    """Get a specific user's review for a specific movie."""
    review = crud.get_review(db, user_id, movie_id)
    if not review:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.post("/{review_id}/upvote", response_model=ReviewOut, summary="Upvote a review")
def upvote_review(review_id: int, db: Session = Depends(get_db)):
    """Mark a review as helpful — increments its helpful_votes count by 1."""
    return crud.upvote_review(db, review_id)
