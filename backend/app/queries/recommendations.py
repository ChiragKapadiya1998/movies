RECOMMENDATIONS_QUERY = """
UNWIND $movieIds AS likedId
MATCH (liked:Movie {id: likedId})
OPTIONAL MATCH (liked)<-[:ACTED_IN]-(actor:Person)-[:ACTED_IN]->(rec:Movie)
WHERE NOT rec.id IN $movieIds
OPTIONAL MATCH (liked)-[:HAS_GENRE]->(g:Genre)<-[:HAS_GENRE]-(rec)
WITH rec,
     collect(DISTINCT liked.title) AS becauseOfMovies,
     collect(DISTINCT actor.name) AS sharedActors,
     collect(DISTINCT g.name) AS sharedGenres
WHERE rec IS NOT NULL
RETURN rec.id AS id, rec.title AS title, rec.year AS year,
       rec.rating AS rating, rec.posterUrl AS posterUrl,
       becauseOfMovies, sharedActors, sharedGenres,
       (size(sharedActors) * 3 + size(sharedGenres) * 2) AS score
ORDER BY score DESC, rec.rating DESC
LIMIT $limit
"""
