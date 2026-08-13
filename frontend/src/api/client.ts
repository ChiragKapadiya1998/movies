import type {
  Genre,
  MovieDetail,
  MovieSummary,
  PersonDetail,
  Recommendation,
  SearchResult,
  ShortestPathResult,
  SimilarMovie,
  CoStar,
  NetworkNode,
} from '../types'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export class ApiError extends Error {
  status: number

  constructor(message: string, status: number) {
    super(message)
    this.status = status
  }
}

async function fetchApi<T>(path: string): Promise<T> {
  const response = await fetch(`${API_URL}${path}`)
  if (!response.ok) {
    let detail = 'Something went wrong'
    try {
      const body = await response.json()
      detail = body.detail || detail
    } catch {
      detail = response.statusText || detail
    }
    throw new ApiError(detail, response.status)
  }
  return response.json()
}

export const api = {
  health: () => fetchApi<{ status: string; database: string }>('/health'),
  search: (q: string) => fetchApi<SearchResult[]>(`/api/search?q=${encodeURIComponent(q)}`),
  featuredMovies: () => fetchApi<MovieSummary[]>('/api/movies/featured'),
  genres: () => fetchApi<Genre[]>('/api/genres'),
  moviesByGenre: (genreId: string) =>
    fetchApi<MovieSummary[]>(`/api/genres/${genreId}/movies`),
  movie: (id: string) => fetchApi<MovieDetail>(`/api/movies/${id}`),
  similarMovies: (id: string) => fetchApi<SimilarMovie[]>(`/api/movies/${id}/similar`),
  person: (id: string) => fetchApi<PersonDetail>(`/api/people/${id}`),
  coStars: (id: string) => fetchApi<CoStar[]>(`/api/people/${id}/costars`),
  network: (id: string) => fetchApi<NetworkNode[]>(`/api/people/${id}/network`),
  shortestPath: (from: string, to: string) =>
    fetchApi<ShortestPathResult>(
      `/api/people/path/shortest?from=${encodeURIComponent(from)}&to=${encodeURIComponent(to)}`,
    ),
  sharedCollaborators: (from: string, to: string) =>
    fetchApi<CoStar[]>(
      `/api/people/collaborators/shared?from=${encodeURIComponent(from)}&to=${encodeURIComponent(to)}`,
    ),
  recommendations: (movieIds: string[]) =>
    fetchApi<Recommendation[]>(
      `/api/recommendations?movieIds=${movieIds.map(encodeURIComponent).join(',')}`,
    ),
}
