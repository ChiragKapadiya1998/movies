import { useCallback, useEffect, useState } from 'react'
import { api, ApiError } from '../api/client'
import ErrorBanner from '../components/ErrorBanner'
import SearchBar from '../components/SearchBar'
import { MovieCard, MovieCardSkeleton } from '../components/MovieCard'
import type { Genre, MovieSummary } from '../types'
import './Home.css'

export default function Home() {
  const [featured, setFeatured] = useState<MovieSummary[]>([])
  const [genres, setGenres] = useState<Genre[]>([])
  const [genreMovies, setGenreMovies] = useState<MovieSummary[]>([])
  const [selectedGenre, setSelectedGenre] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)
  const [genreLoading, setGenreLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const loadInitial = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [movies, genreList] = await Promise.all([api.featuredMovies(), api.genres()])
      setFeatured(movies)
      setGenres(genreList)
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Failed to load data')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    loadInitial()
  }, [loadInitial])

  async function selectGenre(genreId: string) {
    if (selectedGenre === genreId) {
      setSelectedGenre(null)
      setGenreMovies([])
      return
    }
    setSelectedGenre(genreId)
    setGenreLoading(true)
    try {
      const movies = await api.moviesByGenre(genreId)
      setGenreMovies(movies)
    } catch (err) {
      setError(err instanceof ApiError ? err.message : 'Failed to load genre movies')
    } finally {
      setGenreLoading(false)
    }
  }

  const displayMovies = selectedGenre ? genreMovies : featured
  const sectionTitle = selectedGenre
    ? genres.find((g) => g.id === selectedGenre)?.name ?? 'Genre'
    : 'Top Rated Movies'

  return (
    <div>
      <section className="home-hero">
        <h1>Discover the Movie Graph</h1>
        <p>
          Explore actors, films, and genres connected through a graph database. Find co-star
          networks, degrees of separation, and smart recommendations.
        </p>
        <div className="home-search">
          <SearchBar autoFocus />
        </div>
      </section>

      {error && (
        <ErrorBanner
          title="Database unavailable"
          message={error}
          onRetry={loadInitial}
        />
      )}

      <section>
        <h2 className="section-title">Browse by Genre</h2>
        <div className="genre-chips">
          {loading
            ? Array.from({ length: 8 }).map((_, i) => (
                <div key={i} className="skeleton" style={{ width: 80, height: 32, borderRadius: 999 }} />
              ))
            : genres.map((genre) => (
                <button
                  key={genre.id}
                  className={`genre-chip${selectedGenre === genre.id ? ' active' : ''}`}
                  onClick={() => selectGenre(genre.id)}
                >
                  {genre.name} ({genre.movieCount})
                </button>
              ))}
        </div>
      </section>

      <section>
        <h2 className="section-title">{sectionTitle}</h2>
        <div className="grid grid-movies">
          {(loading || genreLoading) &&
            Array.from({ length: 8 }).map((_, i) => <MovieCardSkeleton key={i} />)}
          {!loading && !genreLoading && displayMovies.map((movie) => (
            <MovieCard key={movie.id} movie={movie} />
          ))}
        </div>
      </section>
    </div>
  )
}
