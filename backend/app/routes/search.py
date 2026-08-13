from fastapi import APIRouter, Query

from app.db import run_query
from app.queries.search import (
    FEATURED_MOVIES_QUERY,
    GENRES_QUERY,
    MOVIES_BY_GENRE_QUERY,
    SEARCH_QUERY,
)

router = APIRouter(prefix="/api", tags=["search"])


@router.get("/search")
def search(q: str = Query(min_length=1), limit: int = Query(default=20, le=50)):
    return run_query(SEARCH_QUERY, q=q, limit=limit)


@router.get("/movies/featured")
def featured_movies(limit: int = Query(default=12, le=24)):
    return run_query(FEATURED_MOVIES_QUERY, limit=limit)


@router.get("/genres")
def list_genres():
    return run_query(GENRES_QUERY)


@router.get("/genres/{genre_id}/movies")
def movies_by_genre(genre_id: str, limit: int = Query(default=20, le=50)):
    return run_query(MOVIES_BY_GENRE_QUERY, genreId=genre_id, limit=limit)
