MOVIE_DETAIL_QUERY = """
MATCH (m:Movie {id: $movieId})
OPTIONAL MATCH (m)-[:HAS_GENRE]->(g:Genre)
OPTIONAL MATCH (p:Person)-[r:ACTED_IN]->(m)
WITH m,
     [x IN collect(DISTINCT {id: g.id, name: g.name}) WHERE x.id IS NOT NULL | x] AS genres,
     [x IN collect(DISTINCT {
         id: p.id, name: p.name, role: r.role,
         billingOrder: r.billingOrder, photoUrl: p.photoUrl
     }) WHERE x.id IS NOT NULL | x] AS cast
OPTIONAL MATCH (d:Person)-[:DIRECTED]->(m)
WITH m, genres, cast,
     [x IN collect(DISTINCT {id: d.id, name: d.name, photoUrl: d.photoUrl}) WHERE x.id IS NOT NULL | x] AS directors
RETURN m.id AS id, m.title AS title, m.year AS year, m.rating AS rating,
       m.posterUrl AS posterUrl, genres, cast, directors
"""

SIMILAR_MOVIES_QUERY = """
MATCH (m:Movie {id: $movieId})-[:HAS_GENRE]->(g:Genre)<-[:HAS_GENRE]-(other:Movie)
WHERE other <> m
WITH other, count(g) AS sharedGenres
OPTIONAL MATCH (m:Movie {id: $movieId})<-[:ACTED_IN]-(a:Person)-[:ACTED_IN]->(other)
WITH other, sharedGenres, count(DISTINCT a) AS sharedActors
RETURN other.id AS id, other.title AS title, other.year AS year,
       other.rating AS rating, other.posterUrl AS posterUrl,
       sharedGenres, sharedActors,
       (sharedGenres * 2 + sharedActors * 3) AS score
ORDER BY score DESC, other.rating DESC
LIMIT $limit
"""
