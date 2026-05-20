"""
people.py — Router for people (actors, directors, etc.) endpoints.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.crud import people as crud
from app.schemas.people import PersonCreate, PersonOut

router = APIRouter()


@router.post("/", response_model=PersonOut, status_code=201, summary="Create a person")
def create_person(data: PersonCreate, db: Session = Depends(get_db)):
    """Add a new person (actor, director, writer, etc.) to the database."""
    return crud.create_person(db, data)


@router.get("/{person_id}", response_model=PersonOut, summary="Get a person")
def get_person(person_id: int, db: Session = Depends(get_db)):
    """Get basic info for a person by ID."""
    return crud.get_person(db, person_id)


@router.get("/{person_id}/filmography", summary="Get person filmography")
def get_filmography(person_id: int, db: Session = Depends(get_db)):
    """
    Get all movies a person is credited in, grouped by role.
    Results sorted newest first within each role group.
    """
    return crud.get_filmography(db, person_id)


@router.get("/{person_id}/known-for", summary="Get top 4 movies person is known for")
def get_known_for(person_id: int, db: Session = Depends(get_db)):
    """Return the top 4 highest-rated movies a person is credited in."""
    return crud.get_known_for(db, person_id)
