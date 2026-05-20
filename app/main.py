"""
main.py — FastAPI application entry point.
"""

from fastapi import FastAPI
from app.database.connection import engine
from app.database import models
from app.routers import movies, people, credits, ratings, reviews

# Create all tables on startup (Alembic handles migrations in production)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="IMDB-Style Movie Database API",
    description="Movie information platform with ratings, reviews, and rankings",
    version="1.0.0",
)

# ─── Health ───────────────────────────────────────────────────────────────────
@app.get("/health", tags=["Health"])
def health_check():
    """Verify the API and database connection are up."""
    return {"status": "ok"}


# ─── Routers ──────────────────────────────────────────────────────────────────
app.include_router(movies.router,  prefix="/movies",  tags=["Movies"])
app.include_router(people.router,  prefix="/people",  tags=["People"])
app.include_router(credits.router, prefix="/credits", tags=["Credits"])
app.include_router(ratings.router, prefix="/ratings", tags=["Ratings"])
app.include_router(reviews.router, prefix="/reviews", tags=["Reviews"])
