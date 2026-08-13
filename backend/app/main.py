from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from neo4j.exceptions import ServiceUnavailable

from app.config import get_settings
from app.db import close_driver, verify_connectivity
from app.routes import movies, people, recommendations, search


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    close_driver()


app = FastAPI(
    title="Movie Graph Explorer API",
    description="Graph-powered movie and actor exploration backed by CognoDB",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(search.router)
app.include_router(movies.router)
app.include_router(people.router)
app.include_router(recommendations.router)


@app.get("/health")
def health_check():
    try:
        verify_connectivity()
        return {"status": "ok", "database": "connected"}
    except ServiceUnavailable as exc:
        raise HTTPException(
            status_code=503,
            detail="Database is temporarily unavailable. Please try again later.",
        ) from exc


@app.get("/")
def root():
    return {"message": "Movie Graph Explorer API", "docs": "/docs"}
