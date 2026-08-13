from fastapi import APIRouter, HTTPException, Query

from app.db import run_query, run_query_single
from app.queries.movies import MOVIE_DETAIL_QUERY, SIMILAR_MOVIES_QUERY

router = APIRouter(prefix="/api/movies", tags=["movies"])


@router.get("/{movie_id}")
def get_movie(movie_id: str):
    movie = run_query_single(MOVIE_DETAIL_QUERY, movieId=movie_id)
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie


@router.get("/{movie_id}/similar")
def similar_movies(movie_id: str, limit: int = Query(default=8, le=20)):
    return run_query(SIMILAR_MOVIES_QUERY, movieId=movie_id, limit=limit)
