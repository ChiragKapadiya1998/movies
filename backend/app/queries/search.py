SEARCH_QUERY = """
CALL {
    MATCH (m:Movie)
    WHERE toLower(m.title) CONTAINS toLower($q)
    RETURN m.id AS id, m.title AS name, 'movie' AS type, m.year AS year, m.posterUrl AS imageUrl
    LIMIT $limit
    UNION
    MATCH (p:Person)
    WHERE toLower(p.name) CONTAINS toLower($q)
    RETURN p.id AS id, p.name AS name, 'person' AS type, p.birthYear AS year, p.photoUrl AS imageUrl
    LIMIT $limit
}
RETURN id, name, type, year, imageUrl
LIMIT $limit
"""

FEATURED_MOVIES_QUERY = """
MATCH (m:Movie)
RETURN m.id AS id, m.title AS title, m.year AS year, m.rating AS rating, m.posterUrl AS posterUrl
ORDER BY m.rating DESC
LIMIT $limit
"""

GENRES_QUERY = """
MATCH (g:Genre)
OPTIONAL MATCH (g)<-[:HAS_GENRE]-(m:Movie)
RETURN g.id AS id, g.name AS name, count(m) AS movieCount
ORDER BY g.name
"""

MOVIES_BY_GENRE_QUERY = """
MATCH (g:Genre {id: $genreId})<-[:HAS_GENRE]-(m:Movie)
RETURN m.id AS id, m.title AS title, m.year AS year, m.rating AS rating, m.posterUrl AS posterUrl
ORDER BY m.rating DESC
LIMIT $limit
"""
