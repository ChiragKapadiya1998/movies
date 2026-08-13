import { useCallback, useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { api, ApiError } from '../api/client'
import ErrorBanner from '../components/ErrorBanner'
import EmptyState from '../components/EmptyState'
import PersonCard from '../components/PersonCard'
import { MovieCard, MovieCardSkeleton } from '../components/MovieCard'
import type { MovieDetail, SimilarMovie } from '../types'
import './MovieDetail.css'

export default function MovieDetailPage() {
  const { id } = useParams<{ id: string }>()
  const [movie, setMovie] = useState<MovieDetail | null>(null)
  const [similar, setSimilar] = useState<SimilarMovie[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const load = useCallback(async () => {
    if (!id) return
    setLoading(true)
    setError(null)
    try {
      const [movieData, similarData] = await Promise.all([
        api.movie(id),
        api.similarMovies(id),
      ])
      setMovie(movieData)
      setSimilar(similarData)
    } catch (err) {
      setMovie(null)
      setError(err instanceof ApiError ? err.message : 'Failed to load movie')
    } finally {
      setLoading(false)
    }
  }, [id])

  useEffect(() => {
    load()
  }, [load])

  if (loading) {
    return (
      <div>
        <div className="detail-hero">
          <div className="skeleton" style={{ width: 220, height: 330 }} />
          <div>
            <div className="skeleton" style={{ width: '60%', height: 36, marginBottom: 12 }} />
            <div className="skeleton" style={{ width: '40%', height: 20 }} />
          </div>
        </div>
        <div className="grid grid-movies">
          {Array.from({ length: 4 }).map((_, i) => (
            <MovieCardSkeleton key={i} />
          ))}
        </div>
      </div>
    )
  }

  if (error || !movie) {
    return (
      <div>
        <ErrorBanner title="Could not load movie" message={error ?? 'Movie not found'} onRetry={load} />
        <EmptyState icon="🎬" title="Movie not found" description="Try searching for another title." />
        <Link to="/" className="btn" style={{ marginTop: '1rem', display: 'inline-flex' }}>
          Back to Home
        </Link>
      </div>
    )
  }

  const sortedCast = [...movie.cast].sort((a, b) => a.billingOrder - b.billingOrder)

  return (
    <div>
      <div className="detail-hero">
        <img className="detail-poster" src={movie.posterUrl} alt={movie.title} />
        <div className="detail-info">
          <h1>{movie.title}</h1>
          <div className="detail-meta">
            <span>{movie.year}</span>
            <span className="detail-rating">★ {movie.rating.toFixed(1)}</span>
            {movie.genres.map((g) => (
              <span key={g.id} className="badge">
                {g.name}
              </span>
            ))}
          </div>
          {movie.directors.length > 0 && (
            <p>
              Directed by{' '}
              {movie.directors.map((d, i) => (
                <span key={d.id}>
                  {i > 0 && ', '}
                  <Link to={`/people/${d.id}`}>{d.name}</Link>
                </span>
              ))}
            </p>
          )}
        </div>
      </div>

      <section className="detail-section">
        <h2>Cast</h2>
        {sortedCast.length === 0 ? (
          <EmptyState title="No cast listed" />
        ) : (
          <div className="cast-grid">
            {sortedCast.map((member) => (
              <PersonCard
                key={member.id}
                id={member.id}
                name={member.name}
                photoUrl={member.photoUrl}
                meta={member.role}
              />
            ))}
          </div>
        )}
      </section>

      <section className="detail-section">
        <h2>Similar Movies</h2>
        {similar.length === 0 ? (
          <EmptyState title="No similar movies found" />
        ) : (
          <div className="grid grid-movies">
            {similar.map((s) => (
              <div key={s.id}>
                <MovieCard movie={s} />
                <div className="similar-reason">
                  {s.sharedActors > 0 && `${s.sharedActors} shared actor${s.sharedActors > 1 ? 's' : ''}`}
                  {s.sharedActors > 0 && s.sharedGenres > 0 && ' · '}
                  {s.sharedGenres > 0 && `${s.sharedGenres} shared genre${s.sharedGenres > 1 ? 's' : ''}`}
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  )
}
