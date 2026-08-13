import { useCallback, useEffect, useState } from 'react'
import { api, ApiError } from '../api/client'
import ErrorBanner from '../components/ErrorBanner'
import EmptyState from '../components/EmptyState'
import { MovieCard, MovieCardSkeleton } from '../components/MovieCard'
import type { MovieSummary, Recommendation } from '../types'
import './Recommendations.css'

export default function RecommendationsPage() {
  const [movies, setMovies] = useState<MovieSummary[]>([])
  const [selected, setSelected] = useState<string[]>([])
  const [recommendations, setRecommendations] = useState<Recommendation[]>([])
  const [loading, setLoading] = useState(true)
  const [recLoading, setRecLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    api
      .featuredMovies()
      .then(setMovies)
      .catch(() => setError('Failed to load movies'))
      .finally(() => setLoading(false))
  }, [])

  const toggleMovie = (id: string) => {
    setSelected((prev) =>
      prev.includes(id) ? prev.filter((m) => m !== id) : [...prev, id],
    )
  }

  const getRecommendations = useCallback(async () => {
    if (selected.length === 0) return
    setRecLoading(true)
    setError(null)
    try {
      const recs = await api.recommendations(selected)
      setRecommendations(recs)
    } catch (err) {
      setRecommendations([])
      setError(err instanceof ApiError ? err.message : 'Failed to get recommendations')
    } finally {
      setRecLoading(false)
    }
  }, [selected])

  const selectedMovies = movies.filter((m) => selected.includes(m.id))

  return (
    <div>
      <h1 className="page-title">Graph Recommendations</h1>
      <p className="page-subtitle">
        Select movies you enjoy. We&apos;ll traverse the graph to find titles connected through shared
        actors and genres.
      </p>

      {error && <ErrorBanner message={error} onRetry={getRecommendations} />}

      <section>
        <h2 className="section-title">Your picks</h2>
        {selectedMovies.length > 0 && (
          <div className="rec-picks">
            {selectedMovies.map((m) => (
              <span key={m.id} className="rec-pick">
                {m.title}
                <button onClick={() => toggleMovie(m.id)} aria-label={`Remove ${m.title}`}>
                  ✕
                </button>
              </span>
            ))}
          </div>
        )}

        {loading ? (
          <div className="grid grid-movies">
            {Array.from({ length: 6 }).map((_, i) => (
              <MovieCardSkeleton key={i} />
            ))}
          </div>
        ) : (
          <div className="movie-picker">
            {movies.map((movie) => (
              <button
                key={movie.id}
                className={`movie-picker-item${selected.includes(movie.id) ? ' selected' : ''}`}
                onClick={() => toggleMovie(movie.id)}
              >
                {movie.title} ({movie.year})
              </button>
            ))}
          </div>
        )}

        <button
          className="btn"
          onClick={getRecommendations}
          disabled={selected.length === 0 || recLoading}
        >
          {recLoading ? 'Traversing graph…' : 'Get recommendations'}
        </button>
      </section>

      <section style={{ marginTop: '2.5rem' }}>
        <h2 className="section-title">Recommended for you</h2>
        {selected.length === 0 && (
          <EmptyState
            icon="✨"
            title="Select some movies first"
            description="Pick at least one movie above to get graph-based recommendations."
          />
        )}
        {selected.length > 0 && !recLoading && recommendations.length === 0 && (
          <EmptyState
            icon="🔍"
            title="No recommendations yet"
            description="Click 'Get recommendations' to traverse the graph."
          />
        )}
        {recLoading && (
          <div className="grid grid-movies">
            {Array.from({ length: 4 }).map((_, i) => (
              <MovieCardSkeleton key={i} />
            ))}
          </div>
        )}
        {!recLoading && recommendations.length > 0 && (
          <div className="grid grid-movies">
            {recommendations.map((rec) => (
              <div key={rec.id} className="rec-card">
                <MovieCard movie={rec} />
                <div className="rec-why">
                  {rec.sharedActors.length > 0 && (
                    <div>
                      Shared actors: <strong>{rec.sharedActors.slice(0, 3).join(', ')}</strong>
                    </div>
                  )}
                  {rec.sharedGenres.length > 0 && (
                    <div>
                      Shared genres: <strong>{rec.sharedGenres.join(', ')}</strong>
                    </div>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}
