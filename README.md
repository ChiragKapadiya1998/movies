# Movie Graph Explorer

A graph-powered web application for exploring movies, actors, and their connections — built for the **CognoDB Assignment 2** take-home. Discover co-star networks, find degrees of separation between actors, and get recommendations based on shared cast and genre relationships.

## Why a graph database?

Movie industry data is fundamentally about **relationships**: who acted with whom, which films share genres, how two actors connect through intermediate co-stars. A graph database models this naturally:

| Question | Graph approach | Relational pain |
|----------|----------------|-----------------|
| Co-stars of co-stars (2+ hops) | Single pattern match traversing `ACTED_IN` edges | Recursive CTEs or multiple self-joins |
| Shortest path between two actors | Built-in `shortestPath()` over co-star graph | Expensive recursive queries, hard to optimize |
| Actors who worked with both X and Y | Multi-branch pattern match in one query | Multiple subqueries + intersection |
| Recommendations via shared actors/genres | Traverse from liked movies through shared nodes | Many JOINs, brittle scoring logic |

Nodes and relationships can be extended (e.g. `PRODUCED`, `WROTE`) without schema migrations — the graph grows organically.

## Data model

```mermaid
graph LR
  Person -->|ACTED_IN| Movie
  Person -->|DIRECTED| Movie
  Movie -->|HAS_GENRE| Genre
  Person -->|COLLABORATED_WITH| Person
```

| Node | Properties | Relationships |
|------|------------|---------------|
| `Person` | `id`, `name`, `birthYear`, `photoUrl` | `ACTED_IN` → Movie (role, billingOrder), `DIRECTED` → Movie |
| `Movie` | `id`, `title`, `year`, `rating`, `posterUrl` | `HAS_GENRE` → Genre |
| `Genre` | `id`, `name` | — |

**Dataset:** 65 movies, 78 people, 15 genres (~800+ relationships) — curated public movie metadata.

## Tech stack

- **Database:** [CognoDB Cloud](https://console.cognodb.com) (openCypher over Bolt 5.x)
- **Backend:** Python 3.11+, FastAPI, official Neo4j Python driver
- **Frontend:** React 19, TypeScript, Vite, React Router
- **Deploy:** Render (API) + Vercel (frontend)

## Project structure

```
movie-graph-explorer/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app, CORS, health check
│   │   ├── config.py        # Environment settings
│   │   ├── db.py            # Neo4j driver singleton
│   │   ├── routes/          # API endpoints
│   │   └── queries/         # Parameterized Cypher queries
│   └── scripts/
│       ├── generate_data.py # Regenerate seed JSON
│       ├── seed.py          # Load data into CognoDB
│       └── data/movies.json # Seed dataset
├── frontend/
│   └── src/                 # React pages and components
├── render.yaml              # Render deployment config
└── README.md
```

## Setup

### 1. Create a CognoDB instance

1. Sign up at [console.cognodb.com/signup](https://console.cognodb.com/signup) (free tier, no credit card).
2. Create a **free (c0)** instance and pick a region.
3. Copy the connection URI (`bolt+s://<instance-id>.databases.cognodb.cloud`) and password for user `cognodb`. **Save the password immediately** — it is shown only once.

### 2. Backend

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env with your CognoDB URI and password

# Seed the database
python scripts/seed.py --clear

# Start the API
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend

```bash
cd frontend
npm install
cp .env.example .env
# Default VITE_API_URL=http://localhost:8000

npm run dev
```

Open [http://localhost:5173](http://localhost:5173).

## Main Cypher queries

All queries use **parameterized** placeholders (`$personId`, `$movieIds`, etc.) — no string concatenation.

### Co-star network (multi-hop, 2+ hops)

Finds direct co-stars and second-hop connections through shared films.

```cypher
MATCH (p:Person {id: $personId})-[:ACTED_IN]->(m:Movie)<-[:ACTED_IN]-(coStar:Person)
WHERE coStar <> p
OPTIONAL MATCH (coStar)-[:ACTED_IN]->(m2:Movie)<-[:ACTED_IN]-(secondHop:Person)
WHERE secondHop <> p AND secondHop <> coStar
RETURN coStar, viaMovies, secondHopConnections
```

**Example:** Tom Hanks → co-stars from *Forrest Gump*, *Saving Private Ryan* → their co-stars 2 hops away.

### Shortest path between actors (relational-awkward)

Uses graph path-finding — painful as recursive SQL.

```cypher
MATCH (a:Person {id: $personA}), (b:Person {id: $personB})
MATCH path = shortestPath((a)-[:ACTED_IN|COLLABORATED_WITH*..8]-(b))
RETURN [n IN nodes(path) | n.name] AS pathNodes, length(path) AS hops
```

**Example:** Tom Hanks → *Catch Me If You Can* → Leonardo DiCaprio (1 hop).

### Shared collaborators

Actors who co-starred with **both** selected actors.

```cypher
MATCH (a:Person {id: $personA})-[:ACTED_IN]->(m1:Movie)<-[:ACTED_IN]-(shared:Person)
      -[:ACTED_IN]->(m2:Movie)<-[:ACTED_IN]-(b:Person {id: $personB})
WHERE shared <> a AND shared <> b
RETURN shared, withA, withB
```

### Graph-based recommendations

Movies connected to liked titles through shared actors and genres, ranked by traversal score.

```cypher
UNWIND $movieIds AS likedId
MATCH (liked:Movie {id: likedId})<-[:ACTED_IN]-(actor:Person)-[:ACTED_IN]->(rec:Movie)
WHERE NOT rec.id IN $movieIds
OPTIONAL MATCH (liked)-[:HAS_GENRE]->(g:Genre)<-[:HAS_GENRE]-(rec)
RETURN rec, sharedActors, sharedGenres, score
ORDER BY score DESC
```

## API endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/health` | Database connectivity check |
| GET | `/api/search?q=` | Search movies and people |
| GET | `/api/movies/featured` | Top-rated movies |
| GET | `/api/movies/{id}` | Movie detail + cast + genres |
| GET | `/api/movies/{id}/similar` | Similar movies via graph |
| GET | `/api/people/{id}` | Person detail + filmography |
| GET | `/api/people/{id}/network` | Co-star network (2+ hops) |
| GET | `/api/people/path/shortest?from=&to=` | Degrees of separation |
| GET | `/api/recommendations?movieIds=` | Graph recommendations |

## Deployment

### Backend (Render)

1. Push repo to GitHub.
2. Create a **Web Service** on [Render](https://render.com) pointing to `backend/`.
3. Set environment variables: `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`, `CORS_ORIGINS` (your Vercel URL).
4. Build: `pip install -r requirements.txt`
5. Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Run seed script locally against production URI: `python scripts/seed.py --clear`

Or use the included [`render.yaml`](render.yaml) Blueprint.

### Frontend (Vercel)

1. Import the repo on [Vercel](https://vercel.com).
2. Set root directory to `frontend/`.
3. Set `VITE_API_URL` to your Render backend URL.
4. Deploy.

### Demo checklist

- [x] Seed production CognoDB instance
- [x] Verify `/health` returns `{"status":"ok","database":"connected"}`
- [x] Record ~2 min screen recording: search → person detail → explore path → recommendations
- [x] Add live demo URL after Vercel + Render deploy (see [DEPLOY.md](DEPLOY.md))

## Demo

- **Live app:** https://frontend-fawn-rho-u5z0h80elz.vercel.app
- **API:** https://movie-graph-api.onrender.com
- **GitHub:** https://github.com/ChiragKapadiya1998/movies
- **Screen recording:** [docs/demo/walkthrough.webm](docs/demo/walkthrough.webm) · [GitHub raw link](https://github.com/ChiragKapadiya1998/movies/blob/main/docs/demo/walkthrough.webm)

## Screenshots

| Home | Movie Detail |
|------|--------------|
| ![Home](docs/screenshots/home.png) | ![Movie Detail](docs/screenshots/movie-detail.png) |

| Person Network | Explore |
|----------------|---------|
| ![Person Network](docs/screenshots/person-network.png) | ![Explore](docs/screenshots/explore.png) |

| Recommendations |
|-----------------|
| ![Recommendations](docs/screenshots/recommendations.png) |

## Environment variables

| Variable | Location | Description |
|----------|----------|-------------|
| `NEO4J_URI` | backend | CognoDB Bolt URI |
| `NEO4J_USER` | backend | Default: `cognodb` |
| `NEO4J_PASSWORD` | backend | Instance password |
| `CORS_ORIGINS` | backend | Comma-separated frontend URLs |
| `VITE_API_URL` | frontend | Backend API base URL |

**Never commit `.env` files.**

## License

MIT — built as a take-home assignment submission.
