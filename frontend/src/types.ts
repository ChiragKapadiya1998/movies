export interface MovieSummary {
  id: string
  title: string
  year: number
  rating: number
  posterUrl: string
}

export interface SearchResult {
  id: string
  name: string
  type: 'movie' | 'person'
  year?: number
  imageUrl?: string
}

export interface Genre {
  id: string
  name: string
  movieCount: number
}

export interface CastMember {
  id: string
  name: string
  role: string
  billingOrder: number
  photoUrl?: string
}

export interface MovieDetail extends MovieSummary {
  genres: { id: string; name: string }[]
  cast: CastMember[]
  directors: { id: string; name: string; photoUrl?: string }[]
}

export interface FilmCredit {
  id: string
  title: string
  year: number
  rating: number
  posterUrl: string
  role?: string
}

export interface PersonDetail {
  id: string
  name: string
  birthYear?: number
  photoUrl?: string
  actedIn: FilmCredit[]
  directed: FilmCredit[]
}

export interface CoStar {
  id: string
  name: string
  photoUrl?: string
  sharedMovies: { id: string; title: string }[]
  movieCount: number
}

export interface NetworkNode {
  id: string
  name: string
  photoUrl?: string
  viaMovies: { id: string; title: string }[]
  secondHopConnections: {
    id: string
    name: string
    photoUrl?: string
    viaMovie: string
  }[]
}

export interface PathNode {
  id: string
  name: string
  label: string
  photoUrl?: string
}

export interface ShortestPathResult {
  pathNodes: PathNode[]
  hops: number | null
  relationshipTypes: string[]
}

export interface Recommendation {
  id: string
  title: string
  year: number
  rating: number
  posterUrl: string
  becauseOfMovies: string[]
  sharedActors: string[]
  sharedGenres: string[]
  score: number
}

export interface SimilarMovie extends MovieSummary {
  sharedGenres: number
  sharedActors: number
  score: number
}
