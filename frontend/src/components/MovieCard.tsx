import { Link } from 'react-router-dom'
import type { MovieSummary } from '../types'
import './MovieCard.css'

interface MovieCardProps {
  movie: MovieSummary
}

export function MovieCard({ movie }: MovieCardProps) {
  return (
    <Link to={`/movies/${movie.id}`} className="movie-card">
      <img
        className="movie-card-poster"
        src={movie.posterUrl}
        alt={movie.title}
        loading="lazy"
      />
      <div className="movie-card-body">
        <div className="movie-card-title">{movie.title}</div>
        <div className="movie-card-meta">
          <span>{movie.year}</span>
          <span className="movie-card-rating">★ {movie.rating.toFixed(1)}</span>
        </div>
      </div>
    </Link>
  )
}

export function MovieCardSkeleton() {
  return (
    <div>
      <div className="skeleton skeleton-card" />
      <div className="skeleton skeleton-card-body" />
    </div>
  )
}
