"""
ratings.py — Router for movie ratings.

NOTE: There is no auth system yet. Pass user_id as a query parameter
      for testing. In production this would come from a JWT token.
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.crud import ratings as crud
from app.schemas.ratings import RatingCreate, RatingOut

router = APIRouter()


@router.post("/", response_model=RatingOut, status_code=201, summary="Rate a movie")
def rate_movie(
    data: RatingCreate,
    user_id: int = Query(..., description="ID of the user submitting the rating"),
    db: Session = Depends(get_db),
):
    """
    Create or update a rating (1–10) for a movie.
    One rating per user per movie — submitting again updates the existing rating.
    Also recalculates avg_rating and rating_count on the movie.
    """
    return crud.upsert_rating(db, data, user_id)


@router.get("/", response_model=RatingOut, summary="Get a user's rating for a movie")
def get_rating(
    user_id: int = Query(...),
    movie_id: int = Query(...),
    db: Session = Depends(get_db),
):
    """Get a specific user's rating for a specific movie. Returns 404 if not found."""
    rating = crud.get_rating(db, user_id, movie_id)
    if not rating:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Rating not found")
    return rating
