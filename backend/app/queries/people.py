PERSON_DETAIL_QUERY = """
MATCH (p:Person {id: $personId})
OPTIONAL MATCH (p)-[r:ACTED_IN]->(m:Movie)
WITH p, [x IN collect(DISTINCT {
    id: m.id, title: m.title, year: m.year, rating: m.rating,
    posterUrl: m.posterUrl, role: r.role
}) WHERE x.id IS NOT NULL | x] AS actedIn
OPTIONAL MATCH (p)-[:DIRECTED]->(dm:Movie)
WITH p, actedIn, [x IN collect(DISTINCT {
    id: dm.id, title: dm.title, year: dm.year, rating: dm.rating, posterUrl: dm.posterUrl
}) WHERE x.id IS NOT NULL | x] AS directed
RETURN p.id AS id, p.name AS name, p.birthYear AS birthYear,
       p.photoUrl AS photoUrl, actedIn, directed
"""

COSTARS_QUERY = """
MATCH (p:Person {id: $personId})-[:ACTED_IN]->(m:Movie)<-[:ACTED_IN]-(co:Person)
WHERE co <> p
WITH co, collect(DISTINCT {id: m.id, title: m.title}) AS sharedMovies, count(DISTINCT m) AS movieCount
RETURN co.id AS id, co.name AS name, co.photoUrl AS photoUrl, sharedMovies, movieCount
ORDER BY movieCount DESC
LIMIT $limit
"""

COSTAR_NETWORK_QUERY = """
MATCH (p:Person {id: $personId})-[:ACTED_IN]->(m:Movie)<-[:ACTED_IN]-(coStar:Person)
WHERE coStar <> p
WITH p, coStar, collect(DISTINCT {id: m.id, title: m.title}) AS viaMovies
OPTIONAL MATCH (coStar)-[:ACTED_IN]->(m2:Movie)<-[:ACTED_IN]-(secondHop:Person)
WHERE secondHop <> p AND secondHop <> coStar
WITH coStar, viaMovies,
     collect(DISTINCT {
         id: secondHop.id, name: secondHop.name, photoUrl: secondHop.photoUrl,
         viaMovie: m2.title
     }) AS secondHopConnections
RETURN coStar.id AS id, coStar.name AS name, coStar.photoUrl AS photoUrl,
       viaMovies, secondHopConnections
ORDER BY size(viaMovies) DESC
LIMIT $limit
"""

SHORTEST_PATH_QUERY = """
MATCH (a:Person {id: $personA}), (b:Person {id: $personB})
MATCH path = shortestPath((a)-[:ACTED_IN|COLLABORATED_WITH*..8]-(b))
RETURN [n IN nodes(path) | {
    id: n.id, name: n.name, label: head(labels(n)), photoUrl: n.photoUrl
}] AS pathNodes,
length(path) AS hops,
[r IN relationships(path) | type(r)] AS relationshipTypes
"""

SHARED_COLLABORATORS_QUERY = """
MATCH (a:Person {id: $personA})-[:ACTED_IN]->(m1:Movie)<-[:ACTED_IN]-(shared:Person)-[:ACTED_IN]->(m2:Movie)<-[:ACTED_IN]-(b:Person {id: $personB})
WHERE shared <> a AND shared <> b
WITH shared,
     collect(DISTINCT {movie: m1.title, withPerson: a.name}) AS withA,
     collect(DISTINCT {movie: m2.title, withPerson: b.name}) AS withB
RETURN shared.id AS id, shared.name AS name, shared.photoUrl AS photoUrl, withA, withB
ORDER BY shared.name
LIMIT $limit
"""
