from collections.abc import Generator
from contextlib import contextmanager

from fastapi import HTTPException
from neo4j import Driver, GraphDatabase, Session
from neo4j.exceptions import Neo4jError, ServiceUnavailable

from app.config import get_settings

_driver: Driver | None = None


def get_driver() -> Driver:
    global _driver
    if _driver is None:
        settings = get_settings()
        if not settings.neo4j_uri or not settings.neo4j_password:
            raise HTTPException(
                status_code=503,
                detail="Database is not configured. Set NEO4J_URI and NEO4J_PASSWORD.",
            )
        _driver = GraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )
    return _driver


def close_driver() -> None:
    global _driver
    if _driver is not None:
        _driver.close()
        _driver = None


def verify_connectivity() -> bool:
    driver = get_driver()
    driver.verify_connectivity()
    return True


@contextmanager
def get_session() -> Generator[Session, None, None]:
    driver = get_driver()
    session = driver.session()
    try:
        yield session
    finally:
        session.close()


def run_query(query: str, **params: object) -> list[dict]:
    try:
        with get_session() as session:
            result = session.run(query, params)
            return [record.data() for record in result]
    except (ServiceUnavailable, Neo4jError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Database is temporarily unavailable. Please try again later.",
        ) from exc


def run_query_single(query: str, **params: object) -> dict | None:
    rows = run_query(query, **params)
    return rows[0] if rows else None
