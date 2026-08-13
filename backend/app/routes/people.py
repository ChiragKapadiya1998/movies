from fastapi import APIRouter, HTTPException, Query

from app.db import run_query, run_query_single
from app.queries.people import (
    COSTAR_NETWORK_QUERY,
    COSTARS_QUERY,
    PERSON_DETAIL_QUERY,
    SHARED_COLLABORATORS_QUERY,
    SHORTEST_PATH_QUERY,
)

router = APIRouter(prefix="/api/people", tags=["people"])


@router.get("/{person_id}")
def get_person(person_id: str):
    person = run_query_single(PERSON_DETAIL_QUERY, personId=person_id)
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    return person


@router.get("/{person_id}/costars")
def get_costars(person_id: str, limit: int = Query(default=20, le=50)):
    return run_query(COSTARS_QUERY, personId=person_id, limit=limit)


@router.get("/{person_id}/network")
def get_network(person_id: str, limit: int = Query(default=30, le=100)):
    return run_query(COSTAR_NETWORK_QUERY, personId=person_id, limit=limit)


@router.get("/path/shortest")
def shortest_path(
    from_id: str = Query(alias="from"),
    to_id: str = Query(alias="to"),
):
    result = run_query_single(SHORTEST_PATH_QUERY, personA=from_id, personB=to_id)
    if not result:
        return {"pathNodes": [], "hops": None, "relationshipTypes": []}
    return result


@router.get("/collaborators/shared")
def shared_collaborators(
    from_id: str = Query(alias="from"),
    to_id: str = Query(alias="to"),
    limit: int = Query(default=20, le=50),
):
    return run_query(
        SHARED_COLLABORATORS_QUERY,
        personA=from_id,
        personB=to_id,
        limit=limit,
    )
