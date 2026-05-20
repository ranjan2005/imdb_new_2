"""
movies.py — Router for all movie-related endpoints.
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.crud import movies as crud
from app.schemas.movies import MovieCreate, MovieOut

router = APIRouter()


@router.post("/", response_model=MovieOut, status_code=201, summary="Create a movie")
def create_movie(data: MovieCreate, db: Session = Depends(get_db)):
    """Add a new movie to the database."""
    return crud.create_movie(db, data)


@router.get("/search", summary="Search movies")
def search_movies(
    title: Optional[str] = Query(None, description="Partial title match"),
    genre: Optional[str] = Query(None, description="Filter by genre e.g. Action"),
    year_min: Optional[int] = Query(None, ge=1888),
    year_max: Optional[int] = Query(None),
    min_rating: Optional[float] = Query(None, ge=0, le=10),
    certificate: Optional[str] = Query(None, pattern="^(U|UA|A)$"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """Search movies by title, genre, year range, minimum rating, or certificate."""
    results = crud.search_movies(
        db,
        title=title,
        genre=genre,
        year_min=year_min,
        year_max=year_max,
        min_rating=min_rating,
        certificate=certificate,
        skip=skip,
        limit=limit,
    )
    return results


@router.get("/top-rated", summary="Top rated movies")
def top_rated(db: Session = Depends(get_db)):
    """Return top 50 movies ranked by Bayesian weighted average (minimum 10 ratings)."""
    return crud.get_top_rated(db)


@router.get("/trending", summary="Trending movies")
def trending(db: Session = Depends(get_db)):
    """Return movies with the most new ratings in the last 7 days."""
    return crud.get_trending(db)


@router.get("/{movie_id}", response_model=MovieOut, summary="Get a movie")
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    """Get basic info for a single movie by ID."""
    return crud.get_movie(db, movie_id)


@router.get("/{movie_id}/detail", summary="Get full movie detail")
def get_movie_detail(movie_id: int, db: Session = Depends(get_db)):
    """
    Get full movie detail page data:
    - Movie info
    - Cast & crew grouped by role
    - Rating distribution (1–10)
    - Top 5 reviews by helpful votes
    """
    return crud.get_movie_detail(db, movie_id)
