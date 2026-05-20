"""
credits.py — Router for movie credits (linking people to movies with roles).
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.crud import credits as crud
from app.schemas.credits import CreditCreate, CreditOut

router = APIRouter()


@router.post("/", response_model=CreditOut, status_code=201, summary="Add a credit")
def add_credit(data: CreditCreate, db: Session = Depends(get_db)):
    """
    Link a person to a movie with a role.
    Valid roles: actor, director, writer, cinematographer, music_director.
    Returns 409 if the same person+movie+role combination already exists.
    """
    return crud.add_credit(db, data)


@router.get("/movie/{movie_id}", summary="Get all credits for a movie")
def get_credits_by_movie(movie_id: int, db: Session = Depends(get_db)):
    """Get the full cast & crew list for a movie."""
    return crud.get_credits_by_movie(db, movie_id)
