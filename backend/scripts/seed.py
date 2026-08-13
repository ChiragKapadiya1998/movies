"""Load seed data into CognoDB."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dotenv import load_dotenv
from neo4j import GraphDatabase

from app.config import get_settings

DATA_PATH = Path(__file__).parent / "data" / "movies.json"

CONSTRAINTS = [
    "CREATE CONSTRAINT person_id IF NOT EXISTS FOR (p:Person) REQUIRE p.id IS UNIQUE",
    "CREATE CONSTRAINT movie_id IF NOT EXISTS FOR (m:Movie) REQUIRE m.id IS UNIQUE",
    "CREATE CONSTRAINT genre_id IF NOT EXISTS FOR (g:Genre) REQUIRE g.id IS UNIQUE",
]

INDEXES = [
    "CREATE INDEX person_name IF NOT EXISTS FOR (p:Person) ON (p.name)",
    "CREATE INDEX movie_title IF NOT EXISTS FOR (m:Movie) ON (m.title)",
]


def load_data() -> dict:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"{DATA_PATH} not found. Run: python scripts/generate_data.py"
        )
    with DATA_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def clear_graph(session) -> None:
    session.run("MATCH (n) DETACH DELETE n")


def create_schema(session) -> None:
    for stmt in CONSTRAINTS + INDEXES:
        session.run(stmt)


def seed_genres(session, genres: list) -> None:
    session.run(
        """
        UNWIND $genres AS g
        MERGE (genre:Genre {id: g.id})
        SET genre.name = g.name
        """,
        genres=genres,
    )


def seed_people(session, people: list) -> None:
    session.run(
        """
        UNWIND $people AS p
        MERGE (person:Person {id: p.id})
        SET person.name = p.name,
            person.birthYear = p.birthYear,
            person.photoUrl = p.photoUrl
        """,
        people=people,
    )


def seed_movies(session, movies: list) -> None:
    session.run(
        """
        UNWIND $movies AS m
        MERGE (movie:Movie {id: m.id})
        SET movie.title = m.title,
            movie.year = m.year,
            movie.rating = m.rating,
            movie.posterUrl = m.posterUrl
        """,
        movies=movies,
    )

    session.run(
        """
        UNWIND $movies AS m
        MATCH (movie:Movie {id: m.id})
        UNWIND m.genres AS genreId
        MATCH (genre:Genre {id: genreId})
        MERGE (movie)-[:HAS_GENRE]->(genre)
        """,
        movies=movies,
    )

    session.run(
        """
        UNWIND $movies AS m
        MATCH (movie:Movie {id: m.id})
        UNWIND m.cast AS c
        MATCH (person:Person {id: c.personId})
        MERGE (person)-[r:ACTED_IN]->(movie)
        SET r.role = c.role, r.billingOrder = c.billingOrder
        """,
        movies=movies,
    )

    session.run(
        """
        UNWIND $movies AS m
        MATCH (movie:Movie {id: m.id})
        UNWIND m.directors AS directorId
        MATCH (person:Person {id: directorId})
        MERGE (person)-[:DIRECTED]->(movie)
        """,
        movies=movies,
    )


def seed_collaborations(session) -> None:
    session.run(
        """
        MATCH (a:Person)-[:ACTED_IN]->(m:Movie)<-[:ACTED_IN]-(b:Person)
        WHERE id(a) < id(b)
        MERGE (a)-[:COLLABORATED_WITH]->(b)
        """
    )


def print_stats(session) -> None:
    nodes = session.run("MATCH (n) RETURN labels(n)[0] AS label, count(n) AS count").data()
    rels = session.run("MATCH ()-[r]->() RETURN type(r) AS type, count(r) AS count").data()
    print("\nGraph statistics:")
    for row in nodes:
        print(f"  {row['label']}: {row['count']} nodes")
    for row in rels:
        print(f"  {row['type']}: {row['count']} relationships")


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed CognoDB with movie graph data")
    parser.add_argument("--clear", action="store_true", help="Clear existing graph first")
    args = parser.parse_args()

    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    data = load_data()

    settings = get_settings()
    if not settings.neo4j_uri or not settings.neo4j_password:
        print("Error: Set NEO4J_URI and NEO4J_PASSWORD in backend/.env")
        sys.exit(1)

    driver = GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )

    with driver.session() as session:
        if args.clear:
            print("Clearing existing graph...")
            clear_graph(session)

        print("Creating schema...")
        create_schema(session)

        print(f"Loading {len(data['genres'])} genres...")
        seed_genres(session, data["genres"])

        print(f"Loading {len(data['people'])} people...")
        seed_people(session, data["people"])

        print(f"Loading {len(data['movies'])} movies...")
        seed_movies(session, data["movies"])

        print("Materializing COLLABORATED_WITH edges...")
        seed_collaborations(session)

        print_stats(session)

    driver.close()
    print("\nSeed complete!")


if __name__ == "__main__":
    main()
