from fastapi import APIRouter, Query

from app.db import run_query
from app.queries.recommendations import RECOMMENDATIONS_QUERY

router = APIRouter(prefix="/api/recommendations", tags=["recommendations"])


@router.get("")
def get_recommendations(
    movie_ids: str = Query(alias="movieIds"),
    limit: int = Query(default=12, le=24),
):
    ids = [item.strip() for item in movie_ids.split(",") if item.strip()]
    if not ids:
        return []
    return run_query(RECOMMENDATIONS_QUERY, movieIds=ids, limit=limit)
